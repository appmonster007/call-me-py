# How the analysis works

How callme decides which functions a call can reach. Each section opens with a small program.
Symbols refer to `callme/`; [architecture.md](architecture.md) has the map.

## 1. Values are sets of callables

```python
g = square if flag else double
g(3)                        # g = {square, double}  ->  edges to both
```

`analysis.Interp` evaluates every expression to an abstract value (`model.Vals`), a frozenset
of tokens. A token is anything that can be called or can lead to a call: a closure, a builtin
stub, a class, an instance, a container, a bound method, a descriptor (see the
[token table](architecture.md#data-types-modelpy)). Numbers, strings and other data evaluate
to the empty set and are not tracked, so conditions are never decided and both branches of an
`if` always run.

A call adds an edge to every function in the callee's value whose signature accepts the
arguments. `Interp.bind_args` drops callees with the wrong arity. A call whose callee value is
empty, such as `print(...)` or anything imported from a module outside the program, adds
no edge.

## 2. Contexts: one analysis per entry state

```python
def apply(f, v): return f(v)
apply(square, 1)            # analysed as apply[f={square}]  ->  square
apply(double, 2)            # analysed as apply[f={double}]  ->  double
```

A function is analysed once per **context** (`model.Ctx`). The context holds the values of
the parameters that contain tokens. Parameters with empty values are not recorded, so
`apply(square, 1)` and `apply(square, 2)` share one context. A `Node` is a pair (function,
context). Return values (`State.ret`) and edges are kept per node, so each call of `apply`
returns only what its own `f` returns.

For closures, the context also records the node that created the function:

```python
def make(f):
    def inner(x): return f(x)
    return inner
make(square)(1)             # inner created by make[f={square}]  ->  square only
make(double)(2)
```

`def inner` evaluates to `Closure(inner, parent=<make[f={square}]>)`. When `inner` reads `f`,
`Interp.lookup` follows `ctx.parent` to the environment of the node that created it.

## 3. The global fixpoint

`solver.solve` calls `pipeline.run_passes`, which repeats `solver.step` in rounds:

1. **Roots** (`solver.init_state`). The roots are the module bodies of the entry files,
   `Node(<module>, Ctx())`; other modules join when they are imported (§11). With
   `include_unreachable`, every module body and every other function is also a root, with an
   empty context (its parent is its module's node for top-level functions). This way
   functions that are never called still get their edges.
2. **A round** runs `analysis.analyze` on every node in `State.order`. It joins each node's
   environment summary, return value and edges into the `State`.
3. **Calls during a round.** A call with a new entry state registers a new node
   (`State.resolve`). The call evaluates to whatever `State.ret` holds for the callee so far,
   and later rounds refine it.
4. **New callees first.** A node that was never analysed is `State.fresh`. When a call reaches
   one, `solver.visit` analyses it at once, nested in the caller's visit
   (`Interp.visit_fresh`), and the call then sees its return value. Before that, the caller's
   environment so far is joined into its `State.envs` entry, where a closure defined there
   reads it. Without this, `use(make())` would first enter `use` with nothing for its
   argument, because `make` had not run yet. That context would stay for good, State only
   grows, and so would every context it made in turn. At most `solver.MAX_NEST` (16) visits
   are nested inside one another; deeper fresh callees wait for their turn in the round. On
   the original project-3 this cut the contexts from 262 150 to 31 459, with the same
   function-level graph. project-3 has since been rewritten to mix adapter forms (see
   `examples/project-3/beacon/adapters/__init__.py`); on that version (`PYTHONHASHSEED=0`) the
   analysis takes 9 638 functions, 10 074 contexts and 21 950 edges, in about 67 s.
5. **Stopping.** Solving ends after a round in which nothing changed (`State.changed`). When a
   round makes no other changes, any decorator expression that still evaluated to `EMPTY` is
   confirmed unresolved in `State.unknown_decos`, so a final wave treats it as the identity
   without leaking spurious round-1 bindings for decorator factories whose return value had not
   converged yet. After `max_rounds` rounds (10 000) it raises `RuntimeError` instead.

Values only grow and the abstract domain is finite (§4), so the loop terminates.

**The worklist solver** (`solver="worklist"`, `--solver worklist`, `worklist.solve_worklist`)
reaches the same fixpoint without analysing every node in every round:

1. While a node is analysed, `State.read` records which parts of the state it reads: a
   `deps.DepKey` such as `("ret", callee)`, `("env", parent)`, `("class", cls)`,
   `("inst", obj)`, `("heap", box)` or `("hierarchy", None)`.
2. A join that grows a key (`State.grew`) queues every node that read it. A newly registered
   node is queued too, unless it was already analysed nested in the visit that registered it.
3. When the queue is empty, the pending decorator sites are confirmed as unresolved (as after a
   quiet round), and their nodes are queued. Solving stops once the queue is empty with no new
   unresolved decorator sites. `CallGraphPass(solver="worklist")` reports `self_fixpoint = True`,
   so `pipeline.run_passes` does not step it again unless another pass changes after it.

The results equal the round solver's, except where a function uses up its context budget.
There, the visiting order decides which contexts are created before the widened node `f[*]`
takes the rest, so the contexts can differ. The function-level graph does not.

## 4. Keeping it finite

| Bound | Default | Past it |
|---|---|---|
| contexts per function (`max_contexts`, `--max-contexts`) | 16 | further calls go to one widened node `f[*]` (`Ctx(merged=True)`), whose entry state is the union of all calls that reach it (`State.entry`); `0` makes the analysis context-insensitive |
| closure parent depth (`analysis.MAX_DEPTH`) | 3 | the closure forgets its defining node (`parent=None`), and its free variables are read from the union over every context of the enclosing function |
| arguments bound in a partial (`registry.MAX_PARTIAL_ARGS`) | 4 | the partial is widened to `<partial*>`, passing positional arguments via `*` and widened keyword arguments via `**` (preserving exact `bound_kw` when only positional arguments widened) |
| token nesting inside partial, property, classmethod, staticmethod and stub wrapper arguments (`registry.MAX_PARTIAL_DEPTH`) | 3 | tokens at or past the depth bound are widened into a depth-0 allocation-site heap `Box` (`State.heap`), expanded back via `State.deref` when invoked or read; cyclic wrapper dispatch in `Interp.apply` widens positional arguments into `*args` once and stops |

## 5. Names and scopes

`frontend.scope_locals` precomputes each function's locals: every name it assigns, defines,
imports, catches or binds in a pattern, minus names declared `global` or `nonlocal`.
`Interp.lookup` then resolves a name in this order:

1. inside a comprehension: its variables (`Interp.comp_stack`, see below);
2. inside a class body: the class namespace being built (respecting any `global` or `nonlocal`
   declarations in that class body);
3. a name declared `global` in the current function: the enclosing module's globals (falling
   back to `stubs.BUILTIN_NAMES`);
4. a local of the current function: the current environment;
5. the lexical parents (`FuncInfo.parent`; class bodies are skipped). The first function that
   owns the name answers, with the environment of its node on the `ctx.parent` chain, or with
   the union over all of its nodes when the parent is unknown;
6. a builtin that has a stub (`stubs.BUILTIN_NAMES`) and that nothing shadows;
7. otherwise the empty set.

```python
x = handler
def h(xs):
    [x for x in xs]         # this x is the comprehension's own variable
    x()                     # -> handler, the global
```

A comprehension is a scope of its own, so its `for` targets are not locals of the function
that runs it. Each comprehension variable is stored in that function's environment under a key
that no identifier can clash with, `name@line:col` (`frontend.comp_frame`, recorded in
`FuncInfo.comps`), and only while the comprehension runs. A lambda written inside a
comprehension reads the variables it uses (`FuncInfo.comp_keys`) from its parent's summary,
which keeps exactly those keys (`FuncInfo.comp_captured`).

Annotations are code too, and they run where they are written. Unless the module has
`from __future__ import annotations` (`ModuleInfo.future_annotations`), a `def` evaluates its
parameter and return annotations in the enclosing scope, after the default values and before
the decorators are applied (`frontend.def_annotations` gives CPython's order). `x: T` evaluates
`T` after the assignment, in a module or class body only: a function body leaves the
annotations of its locals alone (PEP 526). Without a value, `obj.attr: T` and `obj[i]: T`
still evaluate `obj` (and `i`). The analysis evaluates exactly these annotations and discards
their values, so only the calls they make count, and the CFG builder emits the call points of
exactly these (`build_cfg(..., annotations)`). A lambda in an annotation is registered like one
in a default value (`scopes.outer_parts`).

```python
def h(x: lookup()) -> None: ...    # -> lookup, when h is defined
class C:
    n: make_type()                 # -> make_type, as the class body runs
def f():
    y: g() = 1                     # g is not called
```

`global x` writes go to `State.extern[module]`, the body of the writer's own module, and
`nonlocal x` writes to `State.extern[owner]`. In flow mode, every node also records the
`global`, `nonlocal` and module-attribute writes it performs (directly or via callees) in
`State.writes[node]`. At a call site, those writes are applied back to the caller's
environment, as a weak join unless the call kills (§6), while other scopes still see the
owner's summary (`State.envs`, which includes `State.extern`). An import
binds a module object or one of its attributes (§11); a module outside the program binds a stub
when it is one of `stubs.STUB_MODULES`, and nothing otherwise.

## 6. Flow sensitivity

```python
f = square
f(1)                        # square only
f = double
f(2)                        # double only
```

By default (`State.flow`), a body is interpreted once, top to bottom, on the **AST**. The
solver does not use the CFG.

- **Assignment** replaces a local's value (a strong update). `:=` is weak, because it may sit
  in a branch that does not run. `del x` clears `x`.
- **`if`**: both branches run on copies of the environment, which are joined afterwards
  (`Interp._path`, `Interp._meet`).
- **Loops** re-run the body until the environment at the loop head stops growing. The
  environments at `break` and `continue` are collected per loop (`LoopFrame`).
- **`return`, `raise`, `break`, `continue`** end the current path (`Interp.live = False`).
  Statements after them are still interpreted, so their call sites get edges, but their state
  never flows into live code.
- **`try`**: a handler starts from the union of every state the body passed through, since any
  point may raise. `finally` starts from the union of every state in the whole statement.
  `with` works the same way, because `__exit__` may swallow an exception.
- **`match`**: the cases are alternatives. A case that does not match falls through with
  whatever its pattern already bound. A capture binds what its part of the pattern is matched
  against (`Interp.match_pattern`):
  - in a class pattern `P(a, h=cb)`, the subject narrowed to what may be an instance of `P`
    (only a user class narrows), then that instance's attribute: `h` for a keyword, and
    `__match_args__[i]` for the i-th positional. `__match_args__` comes from a literal in the
    class body (`ClassInfo.match_args`) or from `@dataclass`. A builtin such as `int(x)`
    matches the subject itself. When it is not known, as with a computed value or a base that
    is no user class, the sub-pattern gets the subject, its contents and every attribute.
  - in a sequence pattern, the elements (`iterate`); `*rest` gets them too
  - in a mapping pattern, the subject's contents; `**rest` gets the subject
  - `as` and `|` bind what their pattern matched, the alternatives of `|` joined
- **Comprehension variables** are dropped afterwards, because they live in their own scope (§5).
- **A call can kill** a variable that the callee writes through `global` or `nonlocal`: the
  written value replaces the old one, as an assignment would. That is sound only when the
  analysis knows every function the call can run, so it is done only for a call through a name
  that holds just its own defs (`Interp.holds_its_def`):

  ```python
  def outer():
      f = square
      def use_double():
          nonlocal f
          f = double
      use_double()            # kills: use_double is exactly this def, and it must write f
      f(1)                    # -> double only
      cb = use_double if flag else other
      cb()                    # no kill: cb may be `other`, which the analysis may not see
  ```

  The names an undecorated plain `def` binds (`FuncInfo.def_names`) carry a marker key in the
  environment, `"\0" + name` (`inexact_key`), while they may hold anything else: from entry
  until the def runs, after any other binding of the name, and after a callee writes it. The
  def clears it, unless some code writes the name through `global`, `nonlocal` or a module
  attribute (`State.extern`). Being part of the environment, the marker is joined where paths
  meet, so a name is exact only if it is on every path. Then the call kills each variable that
  every matching callee assigns on every normal-return path (`FuncInfo.must_writes`): a
  `global` when the caller is the module body, a `nonlocal` when the callee is a def of the
  caller's own scope. Calls inside conditional expressions, stubs and implicit dunder calls, and
  calls in a widened context, never kill.

Other scopes, such as closures, see a node's **summary** (`Interp.summary`, stored in
`State.envs`): every value each local takes anywhere in the body. A closure defined before
`f = double` therefore sees both values. That is sound, because the closure may be called
later. Default values are different: they run once, when the `def` or `lambda` runs, so they
are evaluated there with the current environment and kept per closure (`State.defaults`).
After `x = a; def f(cb=x): ...; x = b`, a call `f()` binds `cb` to `a` only.

With `--flow-insensitive` (`flow_sensitive=False`), each local is the union of all its
bindings, and the body is re-run until that union stops growing. `test_flow_refines` checks
that flow-sensitive edges are a subset of flow-insensitive ones.

## 7. Containers and the heap

```python
handlers = []
handlers.append(on_save)    # stored into the list created on line 1
for h in handlers: h()      # -> on_save
```

A container is collapsed into a single value. A list, set or dict literal, a comprehension,
or a call to `list()` / `set()` / `dict()` evaluates to the union of its elements plus a
`Box(kind, alloc)` token for its allocation site. Tuples are immutable and get no `Box`.

What is stored afterwards goes into `State.heap[box]`. The store operations are:

- `append`, `add`, `extend`, `insert`, `setdefault` and `update` (`Interp._mutate_container`),
  when the receiver holds a `Box` of a kind that has the method (`stubs.MUTATOR_KINDS`) or the
  method resolves to nothing else. A collapsed list that holds an object with its own `append`
  is still appended to;
- `xs[i] = f` (`Interp.assign`, which calls `store`);
- `xs += ys` and `s |= t`.

Reading elements uses `State.deref`, which transitively adds what was stored into every
reachable `Box`. This covers iteration, subscripts, unpacking, `*xs` and stub arguments. Every
alias of a container therefore sees its stores. Contents are not tracked per index or per
key, so `d["a"]()` may call anything stored in `d`. If the receiver has no `Box`, for example a
parameter that received a tuple, the store widens the target expression itself (the `fallback`
case of `Interp.store`).

The keys of a dict are kept apart, in the heap entry of `keys_box(box)`, a
`Box("dict:keys", alloc)` that no value holds. `deref` never sees them, and neither do `d[k]`,
`get`, `values` and `pop`, so a `{Class: handler}` table calls only its handlers:

```python
table = {Order: on_order}
table[Order](o)             # -> on_order, not Order
for cls in table: cls()     # -> Order (and on_order, which the collapsed dict holds)
```

Iteration, unpacking and `*d` (`Interp.iterate`, `State.elements`), `keys()`, `items()`,
`popitem()` and the stubs that take an iterable (`stubs.with_keys`) add the keys
(`State.dict_keys`). They are written by displays and comprehensions, `d[k] = v`,
`setdefault`, `update`, `|` and `|=`, `{**d}`, `dict()`, `fromkeys`, the `collections` dicts
and a dict subclass's `super().__setitem__` (`State.add_dict_keys`), which leaves out the hook
of a defaultdict (`stubs.DEFAULTDICT_HOOK`): it stands only for an unhashable defaultdict, but
the collapse puts it in values such as `sorted(d)`, and as a key it would be yielded and its
factory called. A collapsed value holds the dict's own `Box` next to its values, so iterating
something taken out of it, as in `for h in d[k]` or `for v in d.values()`, also yields the
keys.

An instance of a subclass of a builtin container stands for a `Box` of that kind allocated
with it (`State.builtin_bases`, `State.backing_boxes`):

```python
class Registry(dict):
    def __setitem__(self, k, v):
        super().__setitem__(k, v)
r = Registry(a=on_load)     # the keyword values are stored into r's dict box
r["b"] = on_save            # Registry.__setitem__, then dict.__setitem__ stores on_save
for h in r.values(): h()    # -> on_load, on_save
```

`deref` adds the instance's boxes and their contents, so iteration, subscripts and the stubs
see the elements. Calling the class stores the elements of its argument, unless a user class
surely overrides the builtin `__init__` (and for `tuple` and `frozenset`, `__new__`). Container
methods, `obj[k] = v` and `super()` act on the boxes as long as no user class defines the
method (`Interp.container_boxes`); `super()` also reaches `__init__`, `__setitem__`,
`__getitem__`, `__iter__` and `__new__` (`stubs.CONTAINER_DUNDERS`).

## 8. Classes and objects

```python
class Dog:
    def speak(self): ...
class Cat:
    def speak(self): ...
for a in [Dog(), Cat()]:
    a.speak()               # Dog.speak and Cat.speak, each bound to its own receiver
```

- **`class` statement** (`Interp.s_ClassDef`). The body runs in a class namespace, and the
  names it binds go into `State.class_attrs[cls]`. Evaluating the bases and the `metaclass=`
  keyword fills `State.bases` and `State.metaclasses`. `State.mro` computes the C3 MRO, with a
  depth-first fallback for inconsistent hierarchies.
- **Which class attribute hides which** (`State.lookup_class_attr`, `analysis/mro.py`). A
  class attribute hides those of the bases only if the body binds it on every path through
  it (`ClassInfo.must_attrs`, recorded in `State.class_must`). One bound under an `if`, in a
  loop or a `try` body, deleted again, or set by monkey patching, is joined with the bases'
  instead:

  ```python
  class S(B):
      if fast:
          def run(self): ...
  S().run()                 # S.run and B.run
  ```

  A base expression may be one of several classes (`Base = A if c else B`), so `State.bases`
  keeps one slot per base expression, with each class it may be, and `None` when it may be
  something that is no user class (`object`). There is one C3 MRO per choice of a class in
  each slot (`State.mros`), and a lookup joins over them, so `S(Base).run` finds both
  `A.run` and `B.run`. An ordinary class has one MRO. Past `mro.MAX_ORDERS` (16) choices,
  a single merged order is used in which no class hides another. `__getattr__` is called,
  and a class's metaclass is searched, unless every MRO has a class that surely binds the
  name (`State.surely_has_class_attr`). A dataclass's generated `__init__` binds the fields
  of each MRO in turn.
- **Calling a class.** If a user metaclass defines `__call__`, that is called. Otherwise
  `Interp.instantiate` runs `__new__`, or creates `Instance(cls, alloc=call site)`, and then
  runs `__init__` on the instances that belong to the class. Instances are kept per allocation
  site, so two `Dog()` calls in different places have separate fields (`State.inst_attrs`).
- **Reading `obj.attr`** (`Interp.attribute`):
  - Instance attributes come first, then the class attribute found along the MRO, bound by
    descriptor rules (`bind_attr`, in `analysis/interp/base.py`). A function becomes a `BoundMethod`,
    `classmethod` binds the class, and `staticmethod` returns the plain function.
  - A `property` calls its getter, and a user descriptor has its `__get__` called.
  - If the attribute is known neither statically (`ClassInfo.known_attrs`) nor from the
    analysis, `__getattr__` is called.
  - When `obj` is a class, its own attributes and its metaclass's attributes are found.
- **Writing `obj.attr = v`.** A user `__setattr__` is called if there is one. Otherwise data
  descriptors are tried (`__set__`, a property setter), and then the instance table. Writing
  to a class object updates the class table, so monkey patching `C.m = f` works.
- **Deleting.** `del obj.attr` calls a property deleter or `__delete__`. `del x[k]` calls
  `__delitem__`.
- **`super()`.** The zero-argument form uses the enclosing class and the first parameter, and
  the two-argument form takes both explicitly. Either way, the receiver's MRO is searched after
  the start class. This also works through metaclasses, falling back to `type.__call__`,
  `object.__new__` and `object.__setattr__`.
- **Class creation hooks.** A base's `__init_subclass__`, and a metaclass's `__new__` and
  `__init__`, are called at the class statement (site kind `class`).
- **Dataclasses.** `@dataclass` marks the class with `__dataclass_fields__` and, unless it
  defines its own, gives it a generated `__init__` (`<dataclass_init>`). That binds the
  arguments to the fields as Python does: positional ones to the init fields that are not
  keyword-only, keywords by name, `*args` and `**kwargs` to any field still open. The fields
  come from the annotations of the class body (`ClassInfo.fields`), its dataclass bases' first,
  skipping `ClassVar`. `InitVar`, `field(init=False)`, `field(kw_only=True)` and `_: KW_ONLY`
  are honoured. A default or `default_factory` applies only to a field that no argument surely
  supplies. Then `__post_init__` is called with the `InitVar` values. `replace` calls
  `__init__` with the changes and the old field values, and `asdict` / `astuple` give the field
  values, nested dataclasses flattened. Decorator options such as `kw_only=True` are ignored.
- **Other cases.** Calling an instance calls its `__call__`.

## 9. Implicit calls

`Interp.invoke_dunder` calls a dunder on every `Instance` token whose class (via its MRO)
defines it.

| Syntax | Dunders called | Site kind |
|---|---|---|
| `a + b` and the other 12 binary operators | `__add__`, else the reflected `__radd__` on `b` | `op` |
| `a += b` | `__iadd__`, else `__add__` | `op` |
| `-a`, `+a`, `~a` | `__neg__`, `__pos__`, `__invert__` | `op` |
| `not a` | `__bool__`, else `__len__` | `op` |
| `a < b`, `==`, `!=`, `<=`, `>`, `>=` | `__lt__`, else the reflected `__gt__` on `b` | `op` |
| `x in c` | `__contains__` on `c` | `op` |
| `a[k]`, `a[k] = v`, `del a[k]` | `__getitem__`, `__setitem__`, `__delitem__` | `op` |
| `f"{a}"`, `f"{a!s}"`, `f"{a!r}"` | `__format__`, then `__str__`, then `__repr__`; for `!s`, `__str__` then `__repr__`; for `!r`, `__repr__` | `op` |
| `for x in a`, comprehensions | `__iter__` then `__next__` (`__aiter__` / `__anext__` when async); what has no such method stands for its own elements, as a generator's yields do, and so does an object next to a container `Box` in `a`, which may be one of its elements (`Interp.iter_step`) | `iter` |
| `with a as x` | `__enter__`, `__exit__` (`__aenter__` / `__aexit__` when async) | `with` |
| reading, writing or deleting `obj.attr` | property `fget` / `fset` / `fdel`, `__get__`, `__set__`, `__delete__`, `__getattr__`, `__setattr__` | `attr` |
| `case P(a, h=cb)` | what reading the attributes calls, as for `obj.attr` | `attr` (the pattern) |
| `case [a, *rest]` | `__iter__` then `__next__`, as for `for` | `iter` (the pattern) |
| `obj(...)` | `__call__` | `call` |
| `class C(Base, metaclass=M)` | `__init_subclass__`, `M.__new__`, `M.__init__` | `class` |
| `len`, `str`, `repr`, `bool`, `hash`, `iter`, `next`, `reversed`, `sorted`, `min`, `max` | the matching dunder (`__len__`, `__str__`, ..., `__lt__`) | `call` (via the stub) |

## 10. Stubs for builtins and the standard library

No C code is analysed. Instead, `callme/stubs/` replays on abstract values what a builtin does with
its arguments. It invokes callbacks through `Interp.apply` *at the call site of the
higher-order function*, so `map(f, xs)` inside `main` gives the edge `main -> f`. This matches
a traced run, where C frames are invisible.

| Group | Names |
|---|---|
| higher-order | `map`, `filter`, `sorted`, `min`, `max`, `list.sort` (`key=`), `iter(fn, sentinel)`, `functools.reduce` / `cmp_to_key`, `itertools.accumulate` / `starmap` / `groupby` / `filterfalse` / `takewhile` / `dropwhile` |
| wrappers & dispatch | `functools.partial` / `partialmethod` (flattened and bounded), `functools.cache` / `lru_cache` / `wraps` / `update_wrapper` / `cached_property` / `total_ordering` / `singledispatch` / `singledispatchmethod` |
| containers, pass-through | `list`, `set`, `dict` (each makes a new `Box`), `tuple`, `frozenset`, `enumerate`, `zip`, `collections.defaultdict` / `deque` / `OrderedDict` / `Counter` / `UserDict` / `UserList` / `ChainMap` / `namedtuple`, `itertools.chain` / `chain.from_iterable` / `cycle` / `islice` / `repeat` / `compress` / `zip_longest` / `product` / `permutations` / `combinations` / `combinations_with_replacement` / `pairwise` / `batched` / `tee` / `count`, `dict.get`, and the `.values` / `.items` / `.keys` / `.copy` / `.pop` / `.popleft` / `.popitem` methods |
| dunder triggers | `len`, `str`, `repr`, `bool`, `hash`, `iter`, `next`, `aiter`, `anext`, `reversed`, `any`, `all`, `sum`, `abs`, `round`, `format`, `int`, `float`, `complex`, `bytes` |
| classes & dataclasses | `classmethod`, `staticmethod`, `property`, `super`, `object`, `type`, `dataclasses.dataclass` / `field` / `replace` / `asdict` / `astuple` / `make_dataclass` |
| context managers | `contextlib.contextmanager` / `asynccontextmanager` / `ExitStack` / `AsyncExitStack` / `closing` / `aclosing` / `nullcontext` / `suppress` / `redirect_stdout` / `redirect_stderr` / `chdir` |
| concurrency | `threading.Thread` / `Timer` / `Barrier` (and sync primitives), `concurrent.futures.ThreadPoolExecutor` / `ProcessPoolExecutor` / `Future` / `as_completed` / `wait`, `asyncio.run` / `create_task` / `ensure_future` / `gather` / `wait` / `wait_for` / `shield` / `as_completed` / `to_thread` / `sleep` / `Future` / `TaskGroup` / `Queue` / `get_running_loop` / `get_event_loop` / `new_event_loop` |
| imports | `__import__`, `importlib.import_module` (any module of the program, §11), `builtins` module |
| internal (`<...>` and dotted) | `<partial>`, `<partial*>`, `<partialmethod>`, `<identity>`, `<singledispatch>`, `<cmp_to_key>`, `<dataclass>`, `<dataclass_init>`, `<contextmanager>`, `<exit_stack>`, `<defaultdict>`, `<thread>`, `<executor>`, `<future>`, `<event_loop>`, `<task_group>`, `<async_queue>`, `<property_getter>` / `_setter` / `_deleter`, `type.__call__`, `object.__new__`, `object.__setattr__` |

A builtin name resolves to its stub only when no user binding shadows it. A method stub
(`stubs.METHOD_STUBS`) applies when the receiver holds a `Box` of a kind that has the method
(`stubs.METHOD_KINDS`), even if a collapsed element defines the same name, and otherwise when
nothing else on the receiver matched the attribute. The first rule keeps the result
independent of the order in which values arrive.

## 11. Modules and imports

```python
# main.py                          # pkg/__init__.py            # pkg/core.py
import pkg                         from .core import run        def run(f): return f()
from pkg import run as go
def task(): pass
go(task)                           # main.<module> -> pkg.core.run, pkg.core.run -> main.task
pkg.core.run(task)                 # the same edges, through the submodule attribute
```

**Loading** (`frontend.parse_files`). The entry files are parsed first, then every module they
import, transitively. Every import statement counts, wherever it is: inside a function, a
`try` or an `if TYPE_CHECKING:`. So do `__import__("m")` and `importlib.import_module("m")`
with a string literal. All modules become one `Program`: their functions share one table, and
`Program.modules` maps each dotted name to a `ModuleInfo`.

**Names and resolution.** An entry is named by `frontend.entry_module`: its stem, prefixed by
every enclosing directory that has an `__init__.py`. The first directory that is not a package
is its root. Imports are looked up the way Python's path finder does, in the entry roots and
then in `search_path`:

- in each directory, `name/__init__.py` wins over `name.py`;
- a directory without `__init__.py` is a namespace package, but only when no directory has a
  regular module;
- submodules are searched in their package's directories;
- relative imports count from the importing module's package (`frontend.absolute_module`);
- a module built into the interpreter (`sys.builtin_module_names`) is never a project file,
  and a top-level namespace directory never shadows a standard library module.

An import that names no file stays external. Every id records its module (`FuncId.module`),
so the "module" id style prints `pkg.core.run`.

**Import semantics** (`ModuleLayer`, in `analysis/interp/modules.py`):

- `import a.b.c` runs `a`, `a.b` and `a.b.c` (`Interp.run_module`) and binds `a` to the token
  `Module("a")`; `import a.b.c as x` binds `x` to `Module("a.b.c")`.
- *Running* a module registers its body node `Node(<module>, Ctx())`, so it is analysed. No
  call edge is recorded, because a traced run shows no call into a module body either.
- `from m import n` runs `m` and binds `n` to `Interp.module_attr(m, n)`. That is `n`'s summary
  in `m`'s body, plus what other modules wrote into it (`State.extern`), plus the submodule
  `m.n` if it exists, as Python sets it on its package once it is imported.
- `mod.x` reads the same attribute, and `mod.x = f` joins `f` into `State.extern[mod]`, so
  patching another module is seen by that module's own code.
- `from m import *` binds the names in `ModuleInfo.exports`: the literal `__all__`, or else
  every public module-level name. Those names are added to the importer's locals when the
  program is built (`ProgramBuilder.link_star_imports`), and star imports of star imports are
  followed.

Module bodies are read as summaries, so the import order does not matter, and circular
imports need nothing special. The fixpoint fills in a module's globals before the rounds end.

**Dynamic imports.** Strings are not tracked, so the stub for `__import__(name)` and
`importlib.import_module(name)` returns every module of the program and runs each one
(`Interp.import_any`). That is sound but coarse: `mod.work()` then reaches every loaded
module's `work`.

## 12. What is not modelled

- **Code outside the program.** The standard library and third-party packages are not read;
  only their stubs are known (§10). Changes to `sys.path` at run time are not seen.
- **Module names built from data.** A module that is never named by an import statement or a
  string literal at an import call is not loaded. `importlib.import_module(name)` returns only
  the modules that were loaded, so the plugins named in a list in `dynamic/46_dynamic_import`
  are missed.
- **Builtins without a stub**, such as `getattr`, `setattr`, `eval`, `exec`, and three-argument
  `type()`. Calls through them get no edges.
- **Implicit exceptions.** Only explicit `raise` and `assert` and points inside a `try` body
  can raise. In a handler, `except E as e` binds `e` to an instance of the caught classes.
- **Coroutines and generators.** `await e` calls `__await__` if defined and otherwise has the
  value of `e`; a generator's `yield` values are added to its return value. Calling an `async def`
  runs its body immediately rather than deferring it to an event loop.
- **Deferred annotations.** Annotations are evaluated as in Python 3.12 and 3.13. Python 3.14
  defers them (PEP 649) until something reads `__annotations__`, so there the calls in them are
  an over-approximation.
- **Order dependence.** Context widening depends on the order in which contexts arrive, so
  under tight `--max-contexts` bounds (such as `1`) the fixpoint can depend on iteration order,
  down to function edges. With `--max-contexts 1`, a single `--include-unreachable` run gives
  `classes/16_constructors` and `hof/48_heap_mutation` one spurious edge each, which a run that
  solves reachable code first avoids. The no-argument roots of unreachable code take the only
  precise context, so every real call is merged into `f[*]`. The tests do not compare such runs.
