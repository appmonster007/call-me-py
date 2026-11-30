//! JSON values, written exactly as Python's `json.dumps` writes them, and read back.
//!
//! The writer matches `json.dumps(obj, indent=2)` (graphs) and `json.dump(obj)` (saved states)
//! byte for byte: `ensure_ascii` escapes every character outside `' '..='~'`, objects keep
//! their key order, an indented dump separates items with `",\n"`, and a compact one with
//! `", "` and `": "`. `JsonWriter` writes the indented form directly, without building a
//! `Json` value first; `Json::pretty` uses it too.

use std::fmt::Write as _;

/// A JSON value; objects keep their keys in insertion order.
#[derive(Clone, Debug, PartialEq)]
pub enum Json {
    /// `null`
    Null,
    /// `true` / `false`
    Bool(bool),
    /// an integer
    Int(i64),
    /// a float, written in its shortest round-trip form (`NaN` and `Infinity` as Python does)
    Float(f64),
    /// a string
    Str(String),
    /// an array
    List(Vec<Json>),
    /// an object, as (key, value) pairs in order
    Obj(Vec<(String, Json)>),
}

impl From<&str> for Json {
    fn from(s: &str) -> Json {
        Json::Str(s.to_owned())
    }
}

impl From<String> for Json {
    fn from(s: String) -> Json {
        Json::Str(s)
    }
}

impl From<u32> for Json {
    fn from(n: u32) -> Json {
        Json::Int(i64::from(n))
    }
}

impl From<usize> for Json {
    fn from(n: usize) -> Json {
        Json::Int(i64::try_from(n).unwrap_or(i64::MAX))
    }
}

impl From<f64> for Json {
    fn from(x: f64) -> Json {
        Json::Float(x)
    }
}

impl From<bool> for Json {
    fn from(b: bool) -> Json {
        Json::Bool(b)
    }
}

impl<T: Into<Json>> From<Option<T>> for Json {
    fn from(v: Option<T>) -> Json {
        v.map_or(Json::Null, Into::into)
    }
}

/// Build a `Json::Obj` from `key => value` pairs, in order.
#[macro_export]
macro_rules! obj {
    ($($k:expr => $v:expr),* $(,)?) => {
        $crate::output::json::Json::Obj(vec![$(($k.to_string(), $crate::output::json::Json::from($v))),*])
    };
}

impl Json {
    /// Return the value of key `k` of an object.
    pub fn get(&self, k: &str) -> Option<&Json> {
        match self {
            Json::Obj(items) => items.iter().find(|(key, _)| key == k).map(|(_, v)| v),
            _ => None,
        }
    }

    /// Return the items of a list (an empty slice for other values).
    pub fn items(&self) -> &[Json] {
        match self {
            Json::List(v) => v,
            _ => &[],
        }
    }

    /// Return the string, if this is one.
    pub fn as_str(&self) -> Option<&str> {
        match self {
            Json::Str(s) => Some(s),
            _ => None,
        }
    }

    /// Return the integer, if this is one.
    pub fn as_int(&self) -> Option<i64> {
        match self {
            Json::Int(i) => Some(*i),
            _ => None,
        }
    }

    /// Return the bool, if this is one.
    pub fn as_bool(&self) -> Option<bool> {
        match self {
            Json::Bool(b) => Some(*b),
            _ => None,
        }
    }

    /// Return `json.dumps(self, indent=indent)`.
    pub fn pretty(&self, indent: usize) -> String {
        let mut w = JsonWriter::new(indent, 0);
        w.value(self);
        w.finish()
    }

    /// Return `json.dumps(self)`: no newlines, separators `", "` and `": "`.
    pub fn compact(&self) -> String {
        let mut out = String::new();
        self.write_compact(&mut out);
        out
    }

    /// Append the compact form.
    fn write_compact(&self, out: &mut String) {
        match self {
            Json::Null => out.push_str("null"),
            Json::Bool(b) => out.push_str(if *b { "true" } else { "false" }),
            Json::Int(i) => {
                let _ = write!(out, "{i}");
            }
            Json::Float(x) if x.is_nan() => out.push_str("NaN"),
            Json::Float(x) if x.is_infinite() => out.push_str(if *x > 0.0 { "Infinity" } else { "-Infinity" }),
            Json::Float(x) => {
                let _ = write!(out, "{x:?}");
            }
            Json::Str(s) => write_str(out, s),
            Json::List(v) => {
                out.push('[');
                for (i, x) in v.iter().enumerate() {
                    if i > 0 {
                        out.push_str(", ");
                    }
                    x.write_compact(out);
                }
                out.push(']');
            }
            Json::Obj(v) => {
                out.push('{');
                for (i, (k, x)) in v.iter().enumerate() {
                    if i > 0 {
                        out.push_str(", ");
                    }
                    write_str(out, k);
                    out.push_str(": ");
                    x.write_compact(out);
                }
                out.push('}');
            }
        }
    }
}

/// Writes indented JSON text as `json.dumps(obj, indent=indent)` would, one value at a time.
///
/// Values are written in document order: `begin_obj` or `begin_list` opens a container, `key`
/// starts an item of an object, a scalar method, `value` or another container writes a value,
/// and `end_obj` or `end_list` closes the container. Separators, newlines and indentation are
/// added as the items come.
///
/// The items of one container can be written by several writers, for example on several
/// threads: each one is made with `items_at` and writes some of the items, and `append_items`
/// adds their texts to the writer that opened the container, in order.
pub struct JsonWriter {
    /// the text written so far
    out: String,
    /// spaces per nesting level
    indent: usize,
    /// number of open containers
    level: usize,
    /// whether the innermost open container has no item yet
    first: bool,
    /// whether a key was just written, so that the next value needs no separator
    after_key: bool,
}

impl JsonWriter {
    /// Start a document, with room for `capacity` bytes.
    pub fn new(indent: usize, capacity: usize) -> JsonWriter {
        JsonWriter { out: String::with_capacity(capacity), indent, level: 0, first: true, after_key: false }
    }

    /// Start a writer for items of a container that another writer opened at nesting `level`.
    ///
    /// first  whether these are the container's first items
    pub fn items_at(indent: usize, level: usize, first: bool) -> JsonWriter {
        JsonWriter { out: String::new(), indent, level, first, after_key: false }
    }

    /// Return the text written.
    pub fn finish(self) -> String {
        self.out
    }

    /// Write the separator and indentation that come before a new value.
    #[inline]
    fn item(&mut self) {
        if self.after_key {
            self.after_key = false;
        } else if self.level > 0 {
            self.out.push_str(if self.first { "\n" } else { ",\n" });
            push_indent(&mut self.out, self.indent * self.level);
            self.first = false;
        }
    }

    /// Start an item of the open object with key `k`, and return the writer for its value.
    #[inline]
    pub fn key(&mut self, k: &str) -> &mut JsonWriter {
        self.item();
        write_str(&mut self.out, k);
        self.out.push_str(": ");
        self.after_key = true;
        self
    }

    /// Write the string `s`.
    #[inline]
    pub fn string(&mut self, s: &str) {
        self.item();
        write_str(&mut self.out, s);
    }

    /// Write the string `s`, or `null` for None.
    #[inline]
    pub fn opt_string(&mut self, s: Option<&str>) {
        match s {
            Some(s) => self.string(s),
            None => self.null(),
        }
    }

    /// Write `null`.
    #[inline]
    pub fn null(&mut self) {
        self.item();
        self.out.push_str("null");
    }

    /// Write the number `n`.
    #[inline]
    pub fn uint(&mut self, n: impl Into<u64>) {
        self.item();
        push_uint(&mut self.out, n.into());
    }

    /// Write `true` or `false`.
    #[inline]
    pub fn boolean(&mut self, b: bool) {
        self.item();
        self.out.push_str(if b { "true" } else { "false" });
    }

    /// Write the value `v`.
    pub fn value(&mut self, v: &Json) {
        match v {
            Json::List(xs) => {
                self.begin_list();
                for x in xs {
                    self.value(x);
                }
                self.end_list();
            }
            Json::Obj(items) => {
                self.begin_obj();
                for (k, x) in items {
                    self.key(k).value(x);
                }
                self.end_obj();
            }
            scalar => {
                self.item();
                scalar.write_compact(&mut self.out);
            }
        }
    }

    /// Open an object.
    #[inline]
    pub fn begin_obj(&mut self) {
        self.open('{');
    }

    /// Close the innermost open object.
    #[inline]
    pub fn end_obj(&mut self) {
        self.close('}');
    }

    /// Open a list.
    #[inline]
    pub fn begin_list(&mut self) {
        self.open('[');
    }

    /// Close the innermost open list.
    #[inline]
    pub fn end_list(&mut self) {
        self.close(']');
    }

    /// Open a container with `bracket`.
    fn open(&mut self, bracket: char) {
        self.item();
        self.out.push(bracket);
        self.level += 1;
        self.first = true;
    }

    /// Close the innermost open container with `bracket`.
    fn close(&mut self, bracket: char) {
        self.level -= 1;
        if !self.first {
            self.out.push('\n');
            push_indent(&mut self.out, self.indent * self.level);
        }
        self.out.push(bracket);
        self.first = false;
    }

    /// Append `text`, items of the innermost open container written by an `items_at` writer.
    pub fn append_items(&mut self, text: &str) {
        if !text.is_empty() {
            self.out.push_str(text);
            self.first = false;
        }
    }
}

/// Append the decimal digits of `n`, without going through `fmt`.
#[inline]
pub(crate) fn push_uint(out: &mut String, mut n: u64) {
    let mut buf = [0u8; 20];
    let mut i = buf.len();
    loop {
        i -= 1;
        buf[i] = b'0' + (n % 10) as u8;
        n /= 10;
        if n == 0 {
            break;
        }
    }
    out.push_str(std::str::from_utf8(&buf[i..]).expect("ASCII digits"));
}

/// Spaces copied by `push_indent`, a slice at a time.
const SPACES: &str = "                                                                ";

/// Append `n` spaces.
#[inline]
pub(crate) fn push_indent(out: &mut String, mut n: usize) {
    while n > SPACES.len() {
        out.push_str(SPACES);
        n -= SPACES.len();
    }
    out.push_str(&SPACES[..n]);
}

/// Append `s` as a JSON string with `ensure_ascii` escaping.
///
/// Runs of characters that need no escape are copied a slice at a time.
pub(crate) fn write_str(out: &mut String, s: &str) {
    out.push('"');
    let bytes = s.as_bytes();
    let mut start = 0;
    let mut i = 0;
    while i < bytes.len() {
        let b = bytes[i];
        if (0x20..=0x7e).contains(&b) && b != b'"' && b != b'\\' {
            i += 1;
            continue;
        }
        if start < i {
            out.push_str(&s[start..i]);
        }
        if b < 0x80 {
            match b {
                b'"' => out.push_str("\\\""),
                b'\\' => out.push_str("\\\\"),
                b'\n' => out.push_str("\\n"),
                b'\r' => out.push_str("\\r"),
                b'\t' => out.push_str("\\t"),
                0x08 => out.push_str("\\b"),
                0x0c => out.push_str("\\f"),
                _ => {
                    let _ = write!(out, "\\u{b:04x}");
                }
            }
            i += 1;
        } else {
            let c = s[i..].chars().next().expect("valid UTF-8");
            let mut buf = [0u16; 2];
            for unit in c.encode_utf16(&mut buf) {
                let _ = write!(out, "\\u{unit:04x}");
            }
            i += c.len_utf8();
        }
        start = i;
    }
    if start < bytes.len() {
        out.push_str(&s[start..]);
    }
    out.push('"');
}

/// A JSON syntax error at a byte offset.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct ParseError {
    /// what was wrong
    pub msg: String,
    /// where, as a byte offset
    pub at: usize,
}

impl std::fmt::Display for ParseError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        write!(f, "{} at byte {}", self.msg, self.at)
    }
}

/// Parse a JSON document.
pub fn parse(text: &str) -> Result<Json, ParseError> {
    let mut p = Parser { s: text.as_bytes(), i: 0 };
    let v = p.value()?;
    p.ws();
    if p.i != p.s.len() {
        return Err(p.err("trailing data"));
    }
    Ok(v)
}

/// A recursive-descent JSON parser over bytes.
struct Parser<'s> {
    /// the document
    s: &'s [u8],
    /// the next byte
    i: usize,
}

impl Parser<'_> {
    /// Return an error at the current position.
    fn err(&self, msg: &str) -> ParseError {
        ParseError { msg: msg.into(), at: self.i }
    }

    /// Skip whitespace.
    fn ws(&mut self) {
        while self.i < self.s.len() && matches!(self.s[self.i], b' ' | b'\t' | b'\n' | b'\r') {
            self.i += 1;
        }
    }

    /// Consume `lit` or fail.
    fn lit(&mut self, lit: &str, v: Json) -> Result<Json, ParseError> {
        if self.s[self.i..].starts_with(lit.as_bytes()) {
            self.i += lit.len();
            Ok(v)
        } else {
            Err(self.err("invalid literal"))
        }
    }

    /// Parse one value.
    fn value(&mut self) -> Result<Json, ParseError> {
        self.ws();
        match self.s.get(self.i) {
            None => Err(self.err("unexpected end")),
            Some(b'n') => self.lit("null", Json::Null),
            Some(b't') => self.lit("true", Json::Bool(true)),
            Some(b'f') => self.lit("false", Json::Bool(false)),
            Some(b'"') => Ok(Json::Str(self.string()?)),
            Some(b'[') => {
                self.i += 1;
                let mut v = Vec::new();
                self.ws();
                if self.s.get(self.i) == Some(&b']') {
                    self.i += 1;
                    return Ok(Json::List(v));
                }
                loop {
                    v.push(self.value()?);
                    self.ws();
                    match self.s.get(self.i) {
                        Some(b',') => self.i += 1,
                        Some(b']') => {
                            self.i += 1;
                            return Ok(Json::List(v));
                        }
                        _ => return Err(self.err("expected , or ]")),
                    }
                }
            }
            Some(b'{') => {
                self.i += 1;
                let mut v = Vec::new();
                self.ws();
                if self.s.get(self.i) == Some(&b'}') {
                    self.i += 1;
                    return Ok(Json::Obj(v));
                }
                loop {
                    self.ws();
                    if self.s.get(self.i) != Some(&b'"') {
                        return Err(self.err("expected a key"));
                    }
                    let k = self.string()?;
                    self.ws();
                    if self.s.get(self.i) != Some(&b':') {
                        return Err(self.err("expected :"));
                    }
                    self.i += 1;
                    let x = self.value()?;
                    v.push((k, x));
                    self.ws();
                    match self.s.get(self.i) {
                        Some(b',') => self.i += 1,
                        Some(b'}') => {
                            self.i += 1;
                            return Ok(Json::Obj(v));
                        }
                        _ => return Err(self.err("expected , or }")),
                    }
                }
            }
            Some(_) => self.number(),
        }
    }

    /// Parse a number: an integer, or a float if it has a fraction or an exponent.
    fn number(&mut self) -> Result<Json, ParseError> {
        let start = self.i;
        if self.s.get(self.i) == Some(&b'-') {
            self.i += 1;
        }
        let mut float = false;
        while let Some(&c) = self.s.get(self.i) {
            match c {
                b'0'..=b'9' => {}
                b'.' | b'e' | b'E' | b'+' | b'-' => float = true,
                _ => break,
            }
            self.i += 1;
        }
        let text = std::str::from_utf8(&self.s[start..self.i]).map_err(|_| self.err("invalid number"))?;
        if float {
            return text.parse().map(Json::Float).map_err(|_| self.err("invalid number"));
        }
        text.parse().map(Json::Int).map_err(|_| self.err("invalid number"))
    }

    /// Parse four hex digits.
    fn hex4(&mut self) -> Result<u32, ParseError> {
        let h = self.s.get(self.i..self.i + 4).ok_or_else(|| self.err("short \\u escape"))?;
        let v = u32::from_str_radix(std::str::from_utf8(h).unwrap_or("x"), 16)
            .map_err(|_| self.err("invalid \\u escape"))?;
        self.i += 4;
        Ok(v)
    }

    /// Parse a string, starting at its opening quote.
    fn string(&mut self) -> Result<String, ParseError> {
        self.i += 1;
        let mut out: Vec<u8> = Vec::new();
        loop {
            let Some(&b) = self.s.get(self.i) else {
                return Err(self.err("unterminated string"));
            };
            self.i += 1;
            match b {
                b'"' => break,
                b'\\' => {
                    let Some(&e) = self.s.get(self.i) else {
                        return Err(self.err("unterminated escape"));
                    };
                    self.i += 1;
                    let c = match e {
                        b'"' => '"',
                        b'\\' => '\\',
                        b'/' => '/',
                        b'b' => '\u{8}',
                        b'f' => '\u{c}',
                        b'n' => '\n',
                        b'r' => '\r',
                        b't' => '\t',
                        b'u' => {
                            let mut v = self.hex4()?;
                            if (0xD800..0xDC00).contains(&v) && self.s[self.i..].starts_with(b"\\u") {
                                self.i += 2;
                                let lo = self.hex4()?;
                                v = 0x10000 + ((v - 0xD800) << 10) + (lo.wrapping_sub(0xDC00) & 0x3FF);
                            }
                            char::from_u32(v).unwrap_or('\u{fffd}')
                        }
                        _ => return Err(self.err("invalid escape")),
                    };
                    let mut buf = [0u8; 4];
                    out.extend_from_slice(c.encode_utf8(&mut buf).as_bytes());
                }
                b => out.push(b),
            }
        }
        String::from_utf8(out).map_err(|_| self.err("invalid UTF-8"))
    }
}

#[cfg(test)]
mod tests {
    use super::{Json, parse};

    #[test]
    fn dumps_like_python() {
        let v = Json::Obj(vec![
            ("a".into(), Json::List(vec![Json::Int(1), Json::Str("\u{e9}\"x\"".into())])),
            ("b".into(), Json::Obj(vec![])),
            ("c".into(), Json::List(vec![])),
            ("d".into(), Json::Null),
        ]);
        assert_eq!(
            v.pretty(2),
            "{\n  \"a\": [\n    1,\n    \"\\u00e9\\\"x\\\"\"\n  ],\n  \"b\": {},\n  \"c\": [],\n  \"d\": null\n}"
        );
        assert_eq!(v.compact(), "{\"a\": [1, \"\\u00e9\\\"x\\\"\"], \"b\": {}, \"c\": [], \"d\": null}");
        assert_eq!(Json::Str("\u{1f600}\u{7f}".into()).compact(), "\"\\ud83d\\ude00\\u007f\"");
    }

    #[test]
    fn writes_floats_like_python_repr() {
        let v =
            Json::List(vec![Json::Float(0.25), Json::Float(1.0), Json::Float(f64::NAN), Json::Float(f64::INFINITY)]);
        assert_eq!(v.compact(), "[0.25, 1.0, NaN, Infinity]");
        let w = Json::List(vec![Json::Float(0.25), Json::Float(-1.5e-7), Json::Int(3)]);
        assert_eq!(parse(&w.compact()).unwrap(), w);
    }

    #[test]
    fn parses_what_it_writes() {
        let v = Json::Obj(vec![(
            "k".into(),
            Json::List(vec![Json::Int(-3), Json::Bool(true), Json::Str("\u{1f600}\n".into())]),
        )]);
        assert_eq!(parse(&v.compact()).unwrap(), v);
        assert_eq!(parse(&v.pretty(2)).unwrap(), v);
    }
}
