#!/bin/sh
# Model check: runs the test cases in headless Chrome against a copy of app.html.
# Usage: sh tests/run.sh   (needs Google Chrome; macOS path below, or set CHROME=...)
set -e
DIR=$(cd "$(dirname "$0")/.." && pwd)
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
TMP=$(mktemp -d)
python3 - "$DIR/app.html" "$DIR/tests/app-tests.js" "$TMP/t.html" <<'PY'
import sys
app = open(sys.argv[1]).read(); js = open(sys.argv[2]).read()
open(sys.argv[3], "w").write(app.replace("</body>", "<script>" + js + "</script></body>"))
PY
OUT=$("$CHROME" --headless=new --disable-gpu --virtual-time-budget=4000 --dump-dom "file://$TMP/t.html" 2>/dev/null \
  | sed -n '/<pre id="out">/,/<\/pre>/p' | sed 's/<[^>]*>//g; s/&amp;/\&/g; s/&lt;/</g; s/&gt;/>/g')
rm -rf "$TMP"
echo "$OUT"
echo "$OUT" | grep -q '^FAIL' && { echo "RESULT: FAIL"; exit 1; }
echo "RESULT: $(echo "$OUT" | grep -c '^PASS') checks passed"
