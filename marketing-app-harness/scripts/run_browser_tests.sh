#!/bin/sh
# Model check for marketing-app-harness (stage 4).
# Loads a tests file into a copy of the app, runs it in headless Chrome and prints PASS/FAIL lines.
# Usage: sh run_browser_tests.sh app.html tests/app-tests.js
# Browser: set CHROME=/path/to/chrome, otherwise common macOS/Linux locations are tried.
set -e
[ $# -eq 2 ] || { echo "usage: sh run_browser_tests.sh app.html tests.js"; exit 2; }
APP=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
JS=$(cd "$(dirname "$2")" && pwd)/$(basename "$2")

if [ -z "$CHROME" ]; then
  for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
           "/Applications/Chromium.app/Contents/MacOS/Chromium" \
           google-chrome google-chrome-stable chromium chromium-browser; do
    if [ -x "$c" ] || command -v "$c" >/dev/null 2>&1; then CHROME=$c; break; fi
  done
fi
[ -n "$CHROME" ] || { echo "No Chrome/Chromium found. Set CHROME=... or walk through the cases by hand."; exit 2; }

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
python3 - "$APP" "$JS" "$TMP/t.html" <<'PY'
import sys
app = open(sys.argv[1], encoding="utf-8").read()
js = open(sys.argv[2], encoding="utf-8").read()
open(sys.argv[3], "w", encoding="utf-8").write(app.replace("</body>", "<script>" + js + "</script></body>"))
PY
OUT=$("$CHROME" --headless=new --disable-gpu --virtual-time-budget=4000 --dump-dom "file://$TMP/t.html" 2>/dev/null \
  | sed -n '/<pre id="out">/,/<\/pre>/p' | sed 's/<[^>]*>//g; s/&lt;/</g; s/&gt;/>/g; s/&quot;/"/g; s/&amp;/\&/g')
[ -n "$OUT" ] || { echo "RESULT: no output. Does the tests file write <pre id=\"out\">?"; exit 1; }
echo "$OUT"
if echo "$OUT" | grep -q '^FAIL'; then
  echo "RESULT: $(echo "$OUT" | grep -c '^FAIL') of $(echo "$OUT" | grep -c -E '^(PASS|FAIL)') checks failed"; exit 1
fi
echo "RESULT: $(echo "$OUT" | grep -c '^PASS') checks passed"
