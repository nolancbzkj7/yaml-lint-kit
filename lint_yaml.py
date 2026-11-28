#!/usr/bin/env python3
"""Minimal YAML sanity linter: tabs, duplicate keys, trailing spaces.

Stdlib only. Exits 1 when at least one problem is found.
"""
import argparse
import re
import sys

KEY_RE = re.compile(r"^(\s*)([A-Za-z0-9_.\-]+)\s*:(\s|$)")


def lint(path):
    problems = []
    seen = {}
    with open(path, encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, 1):
            raw = line.rstrip("\n")
            if "\t" in raw:
                problems.append((lineno, "tab", "tab character (YAML forbids indentation tabs)"))
            if raw != raw.rstrip():
                problems.append((lineno, "trailing", "trailing whitespace"))
            m = KEY_RE.match(raw)
            if m:
                indent, key = len(m.group(1)), m.group(2)
                dup = seen.get((indent, key))
                if dup is not None:
                    problems.append((lineno, "duplicate", "duplicate key %r (first at line %d)" % (key, dup)))
                else:
                    seen[(indent, key)] = lineno
    return problems


def main():
    ap = argparse.ArgumentParser(description="Minimal YAML sanity checker")
    ap.add_argument("files", nargs="+", help="YAML files to lint")
    ap.add_argument("--quiet", action="store_true", help="only print the summary")
    args = ap.parse_args()

    total = 0
    for path in args.files:
        try:
            problems = lint(path)
        except OSError as exc:
            print("%s: cannot read: %s" % (path, exc), file=sys.stderr)
            total += 1
            continue
        for lineno, kind, msg in problems:
            if not args.quiet:
                print("%s:%d: %s: %s" % (path, lineno, kind, msg))
        total += len(problems)
        print("%s: %d problem(s)" % (path, len(problems)))
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
