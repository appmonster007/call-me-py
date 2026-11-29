# visualize: rounds vs worklist, visit by visit

`python -m visualize` runs the analysis twice on the same program, once with each fixpoint
algorithm (`solve(prog, solver="rounds")` and `solver="worklist"`). It records every node
visit and writes one self-contained HTML page that compares the two runs. Open the page in a
browser; it needs no server and no network.

```sh
python -m visualize examples/project-1/main.py                 # writes visualize/out/main.html
python -m visualize prog.py -o /tmp/prog.html --json /tmp/prog.json
python -m visualize callme/analysis/__init__.py --flow-insensitive --include-unreachable
python -m visualize examples/project-1/main.py --rust          # the Rust port's solvers instead
```

The options are those of `python -m callme` (`--path`, `--include-unreachable`,
`--max-contexts`, `--flow-insensitive`), and both runs use them. Each solver also runs once
more without tracing, to measure its real wall time; `--no-timing` skips that. Append
`#visit=N` to the page's URL to open the replay at visit N. `--rust` traces the solvers of the
Rust port instead (see [Tracing the Rust port](#tracing-the-rust-port)).

## What the page shows

A *visit* is one call of `solver.visit`: the analysis of one node, that is one function in
one context. Visits are the unit of work on every axis, so both solvers are measured the same
way.

| Section | What it answers |
|---|---|
| Work done | How many visits each solver made and how many changed something. How many came before the last change, and how many after it, which only confirm the fixpoint. Also pipeline rounds, results and untraced wall time. |
| How much is known after each visit | Call edges, contexts, or state growths found so far, against visits. A line that rises earlier reaches the result with less work. The flat end of each line is confirmation. |
| Visit map | One row per node and one column per visit, at the same scale for both solvers. The round solver draws a diagonal sweep per round. The worklist jumps to the nodes whose inputs changed. Coloured marks changed the state; grey ones did not. Click a column to replay from there. |
| Replay | Both solvers side by side after the same number of visits. Each panel shows the node being analysed, what grew and which nodes the visit queued. Every node is a tile: queued, visited earlier in this round, changed by this visit, or not found yet. |
| Visits per phase | A table of the same numbers, phase by phase. |

The phases of a run:

| Phase | Solver | Meaning |
|---|---|---|
| `round k` | rounds | one `step`: every node known at the start of the round, in discovery order |
| `worklist` | worklist | `solve_worklist`: the queue starts with every known node and is drained |
| `decorators confirmed` | worklist | the queue ran empty and unresolved decorator sites were confirmed as the identity, queuing their nodes |
| `confirming round` | worklist | one full `step` that checks the fixpoint |
| `every node requeued` | worklist | the confirming round changed something (a missed dependency), so every node is queued again |
| `... (pipeline round 2)` | worklist | `run_passes` steps the pass until it reports no change, so `solve_worklist` runs a second time from a full queue |

## How the trace is recorded

`trace.record` does not re-implement either solver. It calls `callme.analysis.solve` as
usual, and for the duration of the call it wraps `solver.visit`, `solver.step`,
`worklist.solve_worklist`, `worklist.step` and `State.grew`, putting them back afterwards.
So the trace is exactly what `solve` does, and the state it returns is the normal result.

The worklist's queue is a local variable of `solve_worklist`. At each visit the tracer reads
it from that function's frame. From the change since the previous visit it works out which
nodes that visit queued, and it checks that the queue only lost its front node in between.
If `worklist.py` changes in a way the tracer does not understand, `TraceError` is raised.
`tests/test_visualize.py` replays the recorded queue against the real one for every example.

## Tracing the Rust port

`--rust` draws the same page for the solvers of `callme-rs/`. A compiled solver cannot be
wrapped, so the Rust solvers record the trace themselves. While `State.trace` is set, the
hooks below fill it:

| Hook | Records |
|---|---|
| `solver::visit` | each visit |
| `State::grew` | the keys that the visit grew |
| `CallGraphPass::step` | each pipeline round, and the round solver's `round k` phases |
| `worklist::solve_worklist` | its phases and the nodes it queues |

`callme-dump visits` traces both solvers. It numbers their nodes in shared tables, as `Tables`
does, and prints the trace in the format below. `rust.py` runs it. Unless `--rust-bin PATH`
names a binary, it first runs `cargo build --release --bin callme-dump`, which takes about a
second when nothing changed and makes sure the trace comes from the current sources. Without
tracing, each hook costs one branch, and a traced run reaches the same state as an untraced
one.

On the examples the Rust trace is usually the Python one, visit for visit, but it can differ
in two ways, while both end with the same graph:

- The Rust worklist queues the readers of a grown key in hash order, and Python queues them
  in the order they read the key.
- Python discovers some contexts in an order that depends on its hash seed (see "Known
  differences" in `callme-rs/README.md`).

`tests/test_visualize.py` runs the same consistency checks on the Rust trace of every example.
It also checks that the trace ends with the Python solvers' graph.

## Trace format (`--json`)

```text
title           what was analysed
implementation  "python", or "rust" with --rust
options         include_unreachable, max_contexts, flow_sensitive
nodes           [label, function] per node; nodes are numbered in the round solver's
                discovery order
keys            [kind, label, node] per part of the state that grew (a DepKey; node is -1
                unless the part belongs to a node)
solvers         one per solver:
  name            "rounds" or "worklist"
  seconds         untraced wall time, or null
  roots           nodes known before the first visit
  visits          [node, phase, changed (0/1), grew (key indices), new nodes, new call
                  edges, nodes queued after this visit, depth]; a visit with depth d > 0
                  was nested in the last visit before it of depth d - 1, and its counts
                  leave out its own nested visits
  phases          {kind, run, start, queued, decos}; a phase runs until the next one starts
  final           {nodes, edges, function_edges}
compare         same (identical results), function_edges (same function-level graph),
                contexts_differ (functions whose context sets differ)
```

## Files

| File | Contents |
|---|---|
| `trace.py` | `record` (one solver), `trace_program` (both, plus timing), `Trace.to_dict` |
| `rust.py` | `trace_rust`: the same trace from the Rust port, through `callme-dump visits` |
| `page.py` | `render_page`: the template with the trace inlined |
| `template.html` | the page: HTML, CSS and plain JavaScript, with no libraries |
| `__main__.py` | the command line |
| `out/` | default output directory (ignored by git) |
