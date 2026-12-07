#!/usr/bin/env python3
"""Code check for a single-file HTML app (marketing-app-harness, stage 4).

FAIL  = breaks a fixed rule (network, tracking, secrets, unsafe HTML, code from text, not one file).
WARN  = worth a look, does not fail the check.
Usage: python3 check_app.py app.html [--json]
"""
import json
import re
import sys

FAIL = {
    # rule 2: no external calls
    "network: fetch()": r"\bfetch\s*\(",
    "network: XMLHttpRequest": r"\bXMLHttpRequest\b",
    "network: WebSocket": r"\bWebSocket\s*\(",
    "network: EventSource": r"\bEventSource\s*\(",
    "network: sendBeacon": r"\bsendBeacon\s*\(",
    "network: dynamic import()": r"\bimport\s*\(",
    "network: external URL in src/href/action": r"""\b(src|href|action)\s*=\s*["']\s*(https?:)?//""",
    "network: external CSS import": r"""@import\s+(url\()?\s*["']?(https?:)?//""",
    "network: form posts somewhere": r"""<form[^>]*\baction\s*=\s*["'][^"'#]""",
    # rule 2: no tracking, no keys
    "tracking script": r"gtag\(|google-analytics|googletagmanager|fbq\(|hotjar|plausible|segment\.com|mixpanel",
    "secret or API key": r"""(api[_-]?key\s*[:=]|secret\s*[:=]\s*["']|sk-[A-Za-z0-9]{16,}|Bearer\s+[A-Za-z0-9._-]{12,}|AKIA[0-9A-Z]{16})""",
    # rule 3: one self-contained file
    "not one file: external script": r"""<script[^>]*\bsrc\s*=\s*["'](?!data:)""",
    "not one file: external stylesheet": r"""<link[^>]*rel\s*=\s*["']stylesheet["'][^>]*href\s*=\s*["'](?!data:)""",
    "not one file: iframe": r"<iframe\b",
    # rule 4: text is data
    "code from text: eval": r"\beval\s*\(",
    "code from text: new Function": r"\bnew\s+Function\s*\(",
    "code from text: string timer": r"""\bset(Timeout|Interval)\s*\(\s*["'`]""",
    "unsafe insert: innerHTML/outerHTML": r"\.(inner|outer)HTML\s*\+?=",
    "unsafe insert: insertAdjacentHTML": r"\.insertAdjacentHTML\s*\(",
    "unsafe insert: document.write": r"\bdocument\.write(ln)?\s*\(",
    "unsafe insert: javascript: URL": r"""["']\s*javascript:""",
}

WARN = {
    "browser dialog (alert/confirm/prompt) blocks the page": r"\b(alert|confirm|prompt)\s*\(",
    "window.open": r"\bwindow\.open\s*\(",
    "location / camera / microphone access": r"geolocation|getUserMedia",
    "cookies": r"\bdocument\.cookie\b",
}


def blank_comments(text):
    """Replace comments with spaces (newlines kept) so words in comments are not reported."""
    keep = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"<!--[\s\S]*?-->", keep, text)
    text = re.sub(r"/\*[\s\S]*?\*/", keep, text)
    return re.sub(r"(?m)(?<=[\s;{}])//[^\n]*$|^//[^\n]*$", keep, text)


def find(patterns, text, lines):
    hits = []
    for name, pat in patterns.items():
        for m in re.finditer(pat, text, re.I):
            n = text.count("\n", 0, m.start()) + 1
            hits.append({"rule": name, "line": n, "code": lines[n - 1].strip()[:100]})
    return hits


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        sys.exit("usage: python3 check_app.py app.html [--json]")
    path = args[0]
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    code = blank_comments(text)
    fails = find(FAIL, code, lines)
    warns = find(WARN, code, lines)
    size_kb = len(text.encode("utf-8")) / 1024
    if size_kb > 500:
        warns.append({"rule": f"large file ({size_kb:.0f} KB)", "line": 0, "code": ""})
    for need, rule in [(r"<meta[^>]+charset", "missing <meta charset>"),
                       (r"<meta[^>]+viewport", "missing viewport meta (phones)"),
                       (r"<html[^>]+lang=", "missing lang attribute")]:
        if not re.search(need, text, re.I):
            warns.append({"rule": rule, "line": 0, "code": ""})
    uses_storage = bool(re.search(r"\blocalStorage\b", text))

    if "--json" in argv:
        print(json.dumps({"file": path, "pass": not fails, "fail": fails, "warn": warns,
                          "localStorage": uses_storage}, indent=2))
    else:
        if fails:
            print(f"FAIL: {len(fails)} forbidden pattern(s) found")
            for h in fails:
                print(f"  line {h['line']:>4}  {h['rule']:44} {h['code']}")
        else:
            print("PASS: no forbidden pattern found")
        for h in warns:
            where = f"line {h['line']:>4}  " if h["line"] else ""
            print(f"  WARN {where}{h['rule']}")
        if uses_storage:
            print("  INFO data is kept in localStorage (this browser only)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
