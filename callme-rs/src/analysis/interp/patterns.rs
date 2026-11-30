//! Layer 10 of the interpreter: `match` patterns. What each part of a pattern is matched
//! against, and what its captures bind.

use indexmap::{IndexMap, IndexSet};
use rustc_hash::FxBuildHasher;

use crate::model::{ClassId, Site, SiteKind, TokId, Token, ValBuilder, Vals, is_widen_kind};
use crate::name;
use crate::stubs::{HostState, dataclass_match_args};
use crate::syntax::Name;
use crate::syntax::ast::Pattern;

use super::base::Interp;
use crate::analysis::state::DepKey;

/// Builtin classes whose class pattern takes one positional sub-pattern: the subject itself.
const MATCH_SELF: [&str; 11] =
    ["bool", "bytearray", "bytes", "dict", "float", "frozenset", "int", "list", "set", "str", "tuple"];

/// What each capture of a pattern may bind, in the order the captures are first bound.
pub type Binds = IndexMap<Name, Vals, FxBuildHasher>;

impl Interp<'_> {
    /// Match pattern `p` against a subject that may be `vals`; return what `p` may match.
    ///
    /// Captures are joined into `binds`, so the alternatives of `|` add up. A sub-pattern is
    /// matched against what Python gives it: the elements of a sequence (`iterate`), the
    /// values of a mapping, the attributes of a class pattern's instances (`class_pattern`).
    /// Only class patterns narrow the subject. Value patterns, mapping keys and class names
    /// are evaluated.
    pub fn match_pattern(&mut self, p: &Pattern, vals: Vals, binds: &mut Binds) -> Vals {
        match p {
            Pattern::MatchValue { value, .. } => {
                self.eval(value);
                vals
            }
            Pattern::MatchSequence { patterns, .. } => {
                let site = self.pattern_site(p, SiteKind::Iter);
                let elems = self.iterate(vals, site, false);
                for sub in patterns {
                    match sub {
                        Pattern::MatchStar { name, .. } => {
                            if let Some(n) = name {
                                self.join_bind(binds, *n, elems);
                            }
                        }
                        _ => {
                            self.match_pattern(sub, elems, binds);
                        }
                    }
                }
                vals
            }
            Pattern::MatchMapping { keys, patterns, rest, .. } => {
                for k in keys {
                    self.eval(k);
                }
                let values = self.state.deref(vals);
                for sub in patterns {
                    self.match_pattern(sub, values, binds);
                }
                if let Some(n) = rest {
                    self.join_bind(binds, *n, vals);
                }
                vals
            }
            Pattern::MatchClass { .. } => self.class_pattern(p, vals, binds),
            Pattern::MatchAs { pattern, name, .. } => {
                let got = match pattern {
                    Some(sub) => self.match_pattern(sub, vals, binds),
                    None => vals,
                };
                if let Some(n) = name {
                    self.join_bind(binds, *n, got);
                }
                got
            }
            Pattern::MatchOr { patterns, .. } => {
                let mut out = ValBuilder::new();
                for alt in patterns {
                    let got = self.match_pattern(alt, vals, binds);
                    out.push(got);
                }
                out.finish(&mut self.state.values)
            }
            Pattern::MatchSingleton { .. } | Pattern::MatchStar { .. } => vals,
        }
    }

    /// Join `vals` into the capture `name` of `binds`.
    fn join_bind(&mut self, binds: &mut Binds, name: Name, vals: Vals) {
        let old = binds.get(&name).copied().unwrap_or(crate::model::EMPTY);
        let new = self.u(old, vals);
        binds.insert(name, new);
    }

    /// Match class pattern `p`; return the values in `vals` that may be its instances.
    ///
    /// A keyword sub-pattern is matched against that attribute of those instances
    /// (`attr_value`), and the i-th positional one against the attribute
    /// `__match_args__[i]` names (`positional`). Its implicit calls, such as property
    /// getters, are made at the pattern's "attr" site.
    fn class_pattern(&mut self, p: &Pattern, vals: Vals, binds: &mut Binds) -> Vals {
        let Pattern::MatchClass { cls, patterns, kwd_attrs, kwd_patterns, .. } = p else {
            return vals;
        };
        let classes = self.eval(cls);
        let objs = self.instances_of(vals, classes);
        let site = self.pattern_site(p, SiteKind::Attr);
        for (i, sub) in patterns.iter().enumerate() {
            let got = self.positional(classes, objs, i, site);
            self.match_pattern(sub, got, binds);
        }
        for (&name, sub) in kwd_attrs.iter().zip(kwd_patterns) {
            let got = self.attr_value(objs, name, site);
            self.match_pattern(sub, got, binds);
        }
        objs
    }

    /// Return the values in `vals` that may be instances of a class in `classes`.
    ///
    /// Only user classes narrow: an instance is kept if one of them may be in its MRO, a
    /// class if one of them may be in the MRO of its metaclass, and a widening box always.
    /// With any other class in `classes`, such as a builtin one, or none known, all of `vals`
    /// is kept. `__instancecheck__` and virtual subclasses (`ABC.register`) are not modelled.
    fn instances_of(&mut self, vals: Vals, classes: Vals) -> Vals {
        let mut wanted: Vec<ClassId> = Vec::new();
        for &c in self.toks(classes).iter() {
            match self.state.values.get(c) {
                Token::ClassObj(k) => wanted.push(*k),
                _ => return vals,
            }
        }
        if wanted.is_empty() {
            return vals;
        }
        let mut out: Vec<TokId> = Vec::new();
        for &t in self.toks(vals).iter() {
            let keep = match self.tok(t) {
                Token::Instance { cls, .. } => {
                    let mro = self.state.mro(cls);
                    wanted.iter().any(|w| mro.contains(w))
                }
                Token::ClassObj(c) => self.state.get_metaclasses(c).into_iter().any(|m| {
                    let mro = self.state.mro(m);
                    wanted.iter().any(|w| mro.contains(w))
                }),
                Token::Box { kind, .. } => is_widen_kind(&kind),
                _ => false,
            };
            if keep {
                out.push(t);
            }
        }
        self.state.values.of(out)
    }

    /// Return what the `i`-th positional sub-pattern of a class pattern is matched against.
    ///
    /// That is the attribute that `__match_args__[i]` names, on the instances `objs`, for
    /// each class in `classes` (`match_args`). A builtin class that matches itself
    /// (`MATCH_SELF`) gives its first sub-pattern the whole subject. When the names are not
    /// known for some class, the sub-pattern is matched against the subject, its contents and
    /// every attribute of the instances (`all_attrs`).
    fn positional(&mut self, classes: Vals, objs: Vals, i: usize, site: Site) -> Vals {
        let mut lists: Vec<Option<Vec<Name>>> = Vec::new(); // None: the subject itself
        for &c in self.toks(classes).iter() {
            let got = match self.tok(c) {
                Token::ClassObj(k) => self.match_args(k).map(|ls| ls.into_iter().map(Some).collect()),
                Token::Builtin { name, bound, .. } if MATCH_SELF.contains(&&*name) && bound.is_empty() => {
                    Some(vec![None])
                }
                _ => None,
            };
            match got {
                Some(g) => lists.extend(g),
                None => {
                    let d = self.state.deref(objs);
                    let a = self.all_attrs(objs, site);
                    return self.u(d, a);
                }
            }
        }
        let mut out = ValBuilder::new();
        for names in lists {
            match names {
                None if i == 0 => out.push(objs),
                None => {}
                Some(ns) => {
                    if let Some(&n) = ns.get(i) {
                        let got = self.attr_value(objs, n, site);
                        out.push(got);
                    }
                }
            }
        }
        out.finish(&mut self.state.values)
    }

    /// Return the `__match_args__` class `cls` may have, one per MRO; None if not known.
    ///
    /// In each MRO, the first class that defines it gives it: its literal value
    /// (`ClassInfo::match_args`), or the one that `@dataclass` makes
    /// (`stubs::dataclass_match_args`). It is not known when it is not a literal, when no user
    /// class in some MRO defines it (a base that is no user class, such as a named tuple, may
    /// do so), or when `cls` has more than `mro::MAX_ORDERS` MROs.
    fn match_args(&mut self, cls: ClassId) -> Option<Vec<Vec<Name>>> {
        if !self.state.mro_exact(cls) {
            return None;
        }
        let mut out: Vec<Vec<Name>> = Vec::new();
        for order in self.state.mros(cls) {
            let mut found = false;
            for &c in order.iter() {
                if HostState::has_own_class_attr(self.state, c, name!("__match_args__")) {
                    out.push(self.prog.class(c).match_args.clone()?);
                    found = true;
                    break;
                }
                if let Some(made) = dataclass_match_args(self, c) {
                    out.extend(made);
                    found = true;
                    break;
                }
            }
            if !found {
                return None;
            }
        }
        Some(out)
    }

    /// Return the values of every attribute that the instances in `objs` may have.
    fn all_attrs(&mut self, objs: Vals, site: Site) -> Vals {
        let mut names: IndexSet<Name, FxBuildHasher> = IndexSet::default();
        for &t in self.toks(objs).iter() {
            if let Token::Instance { cls, .. } = self.tok(t) {
                self.state.read(DepKey::Inst(t));
                if let Some(e) = self.state.inst_attrs.get(t) {
                    names.extend(e.keys().copied());
                }
                for &c in self.state.mro(cls).iter() {
                    names.extend(HostState::class_attr_items(self.state, c).into_iter().map(|(n, _)| n));
                }
            }
        }
        let mut out = ValBuilder::new();
        for n in names {
            let got = self.attr_value(objs, n, site);
            out.push(got);
        }
        out.finish(&mut self.state.values)
    }
}
