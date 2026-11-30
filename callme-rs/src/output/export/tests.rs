//! Tests of `export`: `to_json` writes the text of `to_dict`, on one thread and on several.

use crate::model::Style;
use crate::{Options, analyze_source};

use super::{to_dict, to_json};

#[test]
fn streaming_json_matches_dom_pretty_all_modes() {
    let src = r#"
def leaf(x):
    return x

def a():
    return leaf("he\"llo\\né\U0001f600")

def b(f):
    return f()

def wide(x):
    return x

for fn in (a, b):
    wide(fn)

b(a)
"#;
    for style in [Style::Full, Style::Module, Style::Short] {
        let mut opts = Options { id_style: style, ..Options::default() };
        opts.solve.max_contexts = Some(1);
        let cg = analyze_source(src, "test_export.py", opts).expect("valid source");
        for indent in [0, 2, 4] {
            for icfg in [false, true] {
                let streamed = to_json(&cg, indent, icfg);
                let dom = to_dict(&cg, icfg).pretty(indent);
                assert_eq!(streamed, dom, "mismatch for style={style:?} indent={indent} icfg={icfg}");
            }
        }
    }
}

#[test]
fn parallel_streaming_json_matches_dom_pretty() {
    // more than `PAR_MIN` functions and edges, so that the chunks are written on several threads
    let mut src = String::from("def sink(x):\n    return x\n");
    for i in 0..600 {
        src.push_str(&format!("def f{i}():\n    return sink({i})\nf{i}()\n"));
    }
    let cg = analyze_source(&src, "big_export.py", Options::default()).expect("valid source");
    for icfg in [false, true] {
        assert_eq!(to_json(&cg, 2, icfg), to_dict(&cg, icfg).pretty(2));
    }
}
