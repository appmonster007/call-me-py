//! Layer 1 of the state: the tables kept per node, closure, instance and scope: summaries,
//! entry states, return values, default values, instance attributes and the writes to other
//! scopes, with the joins that grow them.

use super::{Env, State, Writes};
use crate::analysis::readers::DepKey;
use crate::model::{EMPTY, FuncId, NodeId, TokId, Vals, Values};
use crate::syntax::Name;

impl State {
    /// Join `vals` into `env[name]`; return True if it grew.
    pub fn join_into(values: &mut Values, env: &mut Env, name: Name, vals: Vals) -> bool {
        match env.get(&name).copied() {
            None => {
                env.insert(name, vals);
                true
            }
            Some(old) => {
                if vals == old || vals == EMPTY {
                    return false;
                }
                let new = values.union(old, vals);
                if new == old {
                    false
                } else {
                    env.insert(name, new);
                    true
                }
            }
        }
    }

    /// Join `env`, default values by parameter name, into those of closure token `tok`.
    ///
    /// A def or lambda records the values its default expressions had when it ran; calls that
    /// leave the parameter open bind them (`Interp::bind_args`). Closures whose parent was
    /// widened away share one token, so their defaults are joined.
    pub fn add_defaults(&mut self, tok: TokId, env: &Env) {
        self.defaults.entry(tok);
        let mut grown = false;
        for (&name, &vals) in env {
            grown |= self.defaults_acc.join(&mut self.defaults, &mut self.values, tok, name, vals, false);
        }
        if grown {
            if let Some(dc) = self.dispatch.as_deref_mut() {
                dc.on_defaults_grew();
            }
            self.grew(DepKey::Defaults(tok));
        }
    }

    /// Materialise and return the default values of closure token `tok`.
    pub fn defaults_of(&mut self, tok: TokId) -> Option<&Env> {
        self.defaults_acc.flush_key(&mut self.defaults, &mut self.values, tok);
        self.defaults.get(tok)
    }

    /// Join `vals` into attribute `name` of instance token `inst`, setting `changed` if it grew.
    pub fn add_inst_attr(&mut self, inst: TokId, name: Name, vals: Vals) {
        let is_new = !self.inst_attrs.get(inst).is_some_and(|e| e.contains_key(&name));
        if self.inst_acc.join(&mut self.inst_attrs, &mut self.values, inst, name, vals, true) {
            self.grew(DepKey::InstAttr(inst, name));
            if is_new {
                self.grew(DepKey::Inst(inst));
            }
        }
    }

    /// Return what has been stored into attribute `name` of instance token `inst` itself.
    pub fn inst_attr(&mut self, inst: TokId, name: Name) -> Vals {
        self.read(DepKey::InstAttr(inst, name));
        self.inst_acc.flush_name(&mut self.inst_attrs, &mut self.values, inst, name);
        self.inst_attrs.get(inst).and_then(|e| e.get(&name)).copied().unwrap_or(EMPTY)
    }

    /// Join `vals` into the writes to variable `name` of `func` made from other scopes.
    ///
    /// These are `global` and `nonlocal` writes, and attribute writes to a module object,
    /// which `func`, a module body, then holds as a global.
    pub fn add_extern(&mut self, func: FuncId, name: Name, vals: Vals) {
        self.extern_.entry(func); // created even when nothing grows, as in Python
        if self.extern_acc.join(&mut self.extern_, &mut self.values, func, name, vals, false) {
            self.grew(DepKey::ExternVar(func, name));
            self.grew(DepKey::Extern(func));
        }
    }

    /// Materialise and return the cross-scope writes targeting `func`.
    pub fn extern_of(&mut self, func: FuncId) -> Option<&Env> {
        self.extern_acc.flush_key(&mut self.extern_, &mut self.values, func);
        self.extern_.get(func)
    }

    /// Materialise and return the cross-scope writes targeting `(func, name)`.
    pub fn extern_val(&mut self, func: FuncId, name: Name) -> Vals {
        self.extern_acc.flush_name(&mut self.extern_, &mut self.values, func, name);
        self.extern_.get(func).and_then(|e| e.get(&name)).copied().unwrap_or(EMPTY)
    }

    /// Join `vals` into the side-effect writes of `node` to `(func, name)`.
    ///
    /// Records `global`, `nonlocal` and module-attribute writes performed directly by `node`
    /// or transitively by its callees, so callers in flow mode can apply them at call sites.
    pub fn add_write(&mut self, node: NodeId, func: FuncId, name: Name, vals: Vals) {
        if self.writes_acc.join(&mut self.writes, &mut self.values, node, func, name, vals) {
            if let Some(dc) = self.dispatch.as_deref_mut() {
                dc.on_writes_grew(node);
            }
            self.grew(DepKey::Writes(node));
        }
    }

    /// Materialise and return the side-effect writes recorded for `node`.
    pub fn writes_of(&mut self, node: NodeId) -> Option<&Writes> {
        if self.writes_acc.is_dirty() {
            self.writes_acc.flush_node(&mut self.writes, &mut self.values, node);
        }
        self.writes.get(node)
    }

    /// Materialise and return the widened entry environment of `node`.
    pub fn entry_of(&mut self, node: NodeId) -> Option<&Env> {
        self.entry_acc.flush_key(&mut self.entry, &mut self.values, node);
        self.entry.get(node)
    }

    /// Materialise and return the summary environment of `node`.
    pub fn env_of(&mut self, node: NodeId) -> Option<&Env> {
        self.envs_acc.flush_key(&mut self.envs, &mut self.values, node);
        self.envs.get(node)
    }

    /// Materialise and return local `name` from `node`'s summary.
    pub fn env_val(&mut self, node: NodeId, name: Name) -> Vals {
        self.envs_acc.flush_name(&mut self.envs, &mut self.values, node, name);
        self.envs.get(node).and_then(|e| e.get(&name)).copied().unwrap_or(EMPTY)
    }

    /// Join `vals` into `envs[node][name]`; return True if it grew.
    pub fn join_env_key(&mut self, node: NodeId, name: Name, vals: Vals) -> bool {
        self.envs_acc.join(&mut self.envs, &mut self.values, node, name, vals, false)
    }

    /// Join every binding of `env` into `envs[node]`, reporting growth; return True if any grew.
    pub fn join_env(&mut self, node: NodeId, env: &Env) -> bool {
        let mut grown = false;
        let func = self.values.node_func(node);
        for (&k, &v) in env {
            if self.envs_acc.join(&mut self.envs, &mut self.values, node, k, v, false) {
                grown = true;
                self.grew(DepKey::EnvVar(node, k));
                self.grew(DepKey::FuncEnv(func, k));
            }
        }
        if grown && !self.flow {
            self.grew(DepKey::Env(node));
        }
        grown
    }

    /// Materialise and return the return value of `node`.
    #[inline]
    pub fn ret_of(&mut self, node: NodeId) -> Vals {
        self.ret_acc.get(&mut self.ret, &mut self.values, node)
    }

    /// Join `ret` into `ret[node]`; return True if it grew.
    pub fn join_ret(&mut self, node: NodeId, ret: Vals) -> bool {
        if self.ret_acc.join(&mut self.ret, &mut self.values, node, ret) {
            if let Some(dc) = self.dispatch.as_deref_mut() {
                dc.on_ret_grew(node);
            }
            return true;
        }
        false
    }
}
