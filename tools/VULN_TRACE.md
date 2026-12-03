# Vulnerability trace: `examples/project-2` (forge)

`forge` registers an insecure codec (`PickleCodec`, whose `decode()` calls
`pickle.loads`) in a string-keyed dispatch table (`Registry`), and
`Application.handle_ingest_batch` decodes an attacker-supplied payload through
that table using an attacker-supplied format string. Recovering the call path
into `PickleCodec.decode` requires following a value through a dict, not just
literal names — exactly what `callme` is built to do.

## 1. Build the call graph

```sh
python -m callme examples/project-2/main.py --id-style module -o project2.json
python -m callme examples/project-2/main.py --id-style module --format dot -o project2.dot
```

`project2.json` holds the full `edges`/`sites` data; `project2.dot` is the
whole-program graph (too large to read by eye — render with Graphviz if you
want it: `dot -Tpng project2.dot -o project2.png`).

## 2. Trace the sink

```sh
python3 tools/vuln_trace.py project2.json --target PickleCodec.decode --out vuln_trace.dot
```

This walks the caller graph backward from every function whose id contains
`PickleCodec.decode` to every entry point (a function with no callers, e.g.
`main.<module>`), prints each simple path it finds, and writes their union as
a small highlighted DOT graph (`vuln_trace.dot`).

Expected output: 10 paths, all through
`Router.handle → Router._invoke → Application.handle_ingest_batch → PickleCodec.decode`
(the 10 come from the middleware chain's possible call orderings).

Add `--siblings` to also draw, in gray, a few of each path node's other
callees — e.g. `Registry.dispatch` and the sibling route handlers off
`Router._invoke` — so the diagram shows what else sits next to the
vulnerable path instead of just the path itself:

```sh
python3 tools/vuln_trace.py project2.json --target PickleCodec.decode --out vuln_trace.dot --siblings
```

## 3. Confirm the sink itself is flagged

```sh
python3 -c "
import json
d = json.load(open('project2.json'))
for s in d['sites']:
    if s['caller'] == 'forge.pipeline.serializers.PickleCodec.decode':
        print(s)
"
```

`pickle.loads(base64.b64decode(payload))` has `targets: []` — an unresolved
call into unstubbed stdlib code, which is how `callme` surfaces a dangerous
external sink instead of silently dropping it (see `docs/output.md`).

## What this demonstrates

`Application.handle_ingest_batch` never names `pickle` or `PickleCodec` — it
only calls `self.codecs.dispatch(fmt)`. The binding lives in a different
module's `build_codec_registry()`. A tracer that treats the registry dict as
opaque, or only follows literal call-site names, cannot produce the path
above; `callme`'s handling of dispatch tables (see
`examples/cases/hof/11_dispatch_tables.py`) is what keeps it.
