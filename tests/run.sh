#!/bin/sh
# Runs the model check for this app with the skill's test runner.
cd "$(dirname "$0")/.." && sh marketing-app-harness/scripts/run_browser_tests.sh app.html tests/app-tests.js
