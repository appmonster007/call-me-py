# Vulnerability trace: `examples/project-2` (forge)

`forge` registers an insecure codec (`PickleCodec`, whose `decode()` calls
`pickle.loads`) in a string-keyed dispatch table (`Registry`), and
`Application.handle_ingest_batch` decodes an attacker-supplied payload through
that table using an attacker-supplied format string. Recovering the call path
into `PickleCodec.decode` requires following a value through a dict, not just
literal names — exactly what `callme` is built to do.

Run every command below from the repository root.

## 1. Trace the sink

```sh
python3 tools/vuln_trace.py examples/project-2/main.py --target PickleCodec.decode --out /tmp/vuln_trace.dot
```

The tool runs `python -m callme` on the entry file itself (`--id-style module`),
then walks the caller graph backward from every function whose id contains
`PickleCodec.decode` to every entry point (a function with no callers, e.g.
`main.<module>`). It prints each simple path it finds and writes their union as
a small highlighted DOT graph (render it with `dot -Tpng /tmp/vuln_trace.dot -o /tmp/vuln_trace.png`).

Expected output: 10 paths, all through
`Router.handle → Router._invoke → Application.handle_ingest_batch → PickleCodec.decode`.
The 10 are two callers of `Router.handle` (`main.run_order_scenarios` and
`main.run_aux_workflows`) times five ways from `Router.handle` to
`Router._invoke`: directly, or through one of the four middlewares' `__call__`.

Add `--siblings` to also draw, in gray, a few of each path node's other
callees — e.g. `Registry.dispatch` and the sibling route handlers off
`Router._invoke` — so the diagram shows what else sits next to the
vulnerable path instead of just the path itself:

```sh
python3 tools/vuln_trace.py examples/project-2/main.py --target PickleCodec.decode --out /tmp/vuln_trace.dot --siblings
```

## 2. Flow sensitivity removes a false path

`Application.handle_batch_digest` is a decoy: it also dispatches on the
request's `format`, but rebinds `codec = JsonCodec()` on the next line, so the
dispatched codec is dead by the time `codec.decode` runs. `--compare` runs
callme a second time with `--flow-insensitive` and overlays the two traces:

```sh
python3 tools/vuln_trace.py examples/project-2/main.py --target PickleCodec.decode --compare --out tools/vuln_trace/project2
```

The precise run finds the 10 paths above. The flow-insensitive run, which
treats `codec` as the union of both bindings, finds 20: the same 10 plus 10
more through `handle_batch_digest`. The command writes the three graphs kept in
`tools/vuln_trace/`:

| File | Shows |
|---|---|
| `project2_precise.dot` | the 10 paths of the default (flow-sensitive) run |
| `project2_imprecise.dot` | the 20 paths of the flow-insensitive run |
| `project2_overlay.dot` | both: edges they share in red, edges only the flow-insensitive run has (the `handle_batch_digest` false path) in amber |

`--disable context-sensitivity` compares against `--max-contexts 0` instead.

## 3. Confirm the sink itself is flagged

```sh
python -m callme examples/project-2/main.py --id-style module -o /tmp/project2.json
python3 -c "
import json
d = json.load(open('/tmp/project2.json'))
for s in d['sites']:
    if s['caller'] == 'forge.pipeline.serializers.PickleCodec.decode':
        print(s)
"
```

`pickle.loads(base64.b64decode(payload))` has `targets: []` — an unresolved
call into unstubbed stdlib code, which is how `callme` surfaces a dangerous
external sink instead of silently dropping it (see `info/docs/output.md`).

## What this demonstrates

`Application.handle_ingest_batch` never names `pickle` or `PickleCodec` — it
only calls `self.codecs.dispatch(req.query.get("format", "json"))`. The binding
lives in a different module's `build_codec_registry()`. A tracer that treats
the registry dict as opaque, or only follows literal call-site names, cannot
produce the path above; `callme`'s handling of dispatch tables (see
`examples/cases/hof/11_dispatch_tables.py`) is what keeps it. Its flow
sensitivity is what keeps the `handle_batch_digest` false path out.
