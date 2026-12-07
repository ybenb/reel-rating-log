#!/usr/bin/env python3
"""Code check: looks for forbidden patterns in a single-file HTML app."""
import re, sys

FORBIDDEN = {
    "network: fetch()": r"\bfetch\s*\(",
    "network: XMLHttpRequest": r"XMLHttpRequest",
    "network: WebSocket": r"\bWebSocket\b",
    "network: sendBeacon": r"sendBeacon",
    "external script/style/image": r"""(src|href)\s*=\s*["']\s*(https?:)?//""",
    "external import": r"""@import\s+url\(\s*["']?(https?:)?//|import\s+.*from\s+["']https?:""",
    "tracking": r"gtag\(|google-analytics|googletagmanager|fbq\(|hotjar|plausible",
    "api key": r"(api[_-]?key|sk-[A-Za-z0-9]{10,}|Bearer\s+[A-Za-z0-9])",
    "code from text: eval": r"\beval\s*\(",
    "code from text: new Function": r"new\s+Function\s*\(",
    "unsafe insert: innerHTML": r"\.innerHTML\s*[+]?=",
    "unsafe insert: document.write": r"document\.write\s*\(",
}

def main(path):
    text = open(path, encoding="utf-8").read()
    hits = []
    for name, pat in FORBIDDEN.items():
        for m in re.finditer(pat, text, re.I):
            line = text.count("\n", 0, m.start()) + 1
            hits.append((name, line, text.splitlines()[line - 1].strip()[:90]))
    if hits:
        print(f"FAIL: {len(hits)} forbidden pattern(s) found")
        for name, line, src in hits:
            print(f"  line {line:>4}  {name:32} {src}")
        sys.exit(1)
    print("PASS: no forbidden pattern found")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python3 check_app.py app.html")
    main(sys.argv[1])
