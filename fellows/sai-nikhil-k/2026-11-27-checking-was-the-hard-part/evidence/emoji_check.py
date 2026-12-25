#!/usr/bin/env python3
"""emoji_check.py — one of the post's real Python/Rust differences, reproduced.

The post: "when Python writes JSON tool calls, it escapes certain characters
(e.g., an emoji) by replacing them with text codes. Rust wrote those characters
as is, so the two prompts differed by a few bytes."

Python's json.dumps (default ensure_ascii=True) and Rust's serde_json::to_string
(evidence/emoji_json, serde_json 1.0.140) each write the same string; this prints
both byte strings and a record in the post's own shape (first differing byte,
both lengths) — without the text, as their logs kept it.

Also checks the post's test-count arithmetic: 20 yes/no options, 1 s per test.
usage: python3 emoji_check.py <path to emoji_json binary>
"""
import json, platform, subprocess, sys, time

RUST = sys.argv[1]
TEXT = "Rust's mascot is a crab 🦀"

py = json.dumps(TEXT).encode()                          # Python's default
rs = subprocess.run([RUST, TEXT], capture_output=True, check=True).stdout.rstrip(b"\n")
first = next(i for i, (a, b) in enumerate(zip(py, rs)) if a != b)

print(f"# {time.strftime('%Y-%m-%d %H:%M')} · Python {platform.python_version()} json · Rust serde_json 1.0.140")
print(f"text:   {TEXT!r}  ({len(TEXT.encode())} bytes as UTF-8)")
print(f"python: {py.decode()}   ({len(py)} bytes)")
print(f"rust:   {rs.decode()}   ({len(rs)} bytes)")
print(f"same meaning when parsed back: {json.loads(py) == json.loads(rs) == TEXT}")
print("record (the post's shape, no text):")
print(f"  first diff:  byte {first}")
print(f"  python:      {len(py)} bytes")
print(f"  rust:        {len(rs)} bytes")
n = 2 ** 20
print(f"tests: 2^20 = {n:,} combinations; at 1 s each = {n / 86400:.2f} days")
