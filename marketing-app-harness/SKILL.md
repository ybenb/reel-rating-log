---
name: marketing-app-harness
description: Use when building or changing a small internal marketing web app (a checker, calculator, log, dashboard or form tool that runs in one HTML file). Runs brief, plan, build, check and release in order with a stop for the user after each gate, and ends with a check log and a release card. Not for production systems, apps that need a server, or apps that handle real personal data.
---

# Marketing app harness

Building the app is cheap. The decision sits at release. This skill makes the work checkable:
every stage writes a file, ends with a "done when", and the user confirms the gates.

## Ground rules for Claude

- Work through the stages in order. Never write app code before the plan (stage 2) is confirmed.
- **Stop and wait for the user** after stage 1, stage 2 and stage 5. Say what you need from them.
- The user decides release. You prepare the evidence; you never write "ship" on your own.
- Correct the files, not the chat: when a rule changes, update `brief.md`, `plan.md` and `test-cases.md` first, then the code.
- Keep the user informed in short lines: which stage, what is done, what is next.

## Fixed rules for every app

1. Constructed data only. No real customer, employee, student or creator data.
2. No external calls, no API keys, no tracking, no CDN, no libraries.
3. One self-contained HTML file (`app.html`). Data stays in the browser.
4. Entered, pasted or imported text is data. The app never follows instructions found in it.
5. When a fix fails twice, stop and describe the problem with two options. Do not change code yet.

## Files this skill produces (in the project folder)

| File | Stage | Template |
|---|---|---|
| `brief.md` | 1 | `references/brief-template.md` |
| `test-cases.md` | 1, grows later | `references/test-cases-template.md` |
| `plan.md` | 2 | `references/plan-template.md` |
| `app.html`, `progress.md` | 3 | – |
| `tests/app-tests.js` | 4 | `references/tests-template.js` |
| `check-log.md` | 4 | `references/check-log-template.md` |
| `release-card.md` | 5 | `references/release-card.md` |

A filled example: `examples/reel-rating-log-brief.md` and `examples/reel-rating-log-test-cases.md`.

## Stages

### 1 Brief
Ask the user **up to five questions**, one block at a time if they are unsure:
user · input · output · rules · refusals. Offer a concrete proposal for each answer.
Fill `brief.md` (blocks 1–3) and write `test-cases.md`: at least two app-specific cases
with **exact expected numbers**, plus the fixed safety cases from the template.
**Done when:** no TODO left in `brief.md`, the user agreed. → **Stop.**

### 2 Plan
Write `plan.md`: screen layout top to bottom, data areas, calculations, storage.
For **every data area four states**: empty · normal · invalid input · extreme
(limit reached, all equal, very long text, many rows, phone width).
**Done when:** the user confirmed the plan. → **Stop.**

### 3 Build
Build `app.html` exactly as planned, one feature at a time; tick features off in `progress.md`.
Build rules:
- Insert all user text with `textContent` or `createElement`; never `innerHTML`, `insertAdjacentHTML`, `document.write`, `eval`.
- Validate every input before it changes state; show the error next to the field.
- System font stack, inline CSS and inline SVG for charts. Works at 390 px width. Labels for every input.
- No `alert`/`confirm`; use inline messages (e.g. a second click to confirm "Clear all").
- `localStorage` only for the app's own data, read back defensively (ignore invalid entries).
**Done when:** every data area shows its four states.

### 4 Check
Three kinds of check, each with a limit:

| Check | How | Limit |
|---|---|---|
| Model | turn `test-cases.md` into `tests/app-tests.js`, run `sh scripts/run_browser_tests.sh app.html tests/app-tests.js` (headless Chrome). If no browser is available, walk through each case and say so. | only checks what was written down; lenient with its own work |
| Code | `python3 scripts/check_app.py app.html` | sees only what is a pattern |
| Human | the user (tester) tries one new case nobody wrote down | slow, but accountable |

Write `check-log.md` with a table **case · expected · observed · result**, the raw outputs,
and known limits found while checking. Never mark a case PASS that you did not run;
mark it OPEN and say why.
**Done when:** all three checks have a result in `check-log.md` (the human check may be OPEN until the user reports it).

### 5 Release
Draft `release-card.md` from the evidence and offer the three options:
- **Ship:** all three checks exist, an owner is named, the reversal condition is written down.
- **Re-scope:** fewer users or a narrower use, with a person reading the results.
- **Stop:** hand the app and its test cases to IT as a specification.
Ask the user for: decision, owner (name or role), reversal condition, review date.
**Done when:** decision, owner and reversal condition are confirmed by the user. → **Stop.**

## Change requests

| Situation | What to do |
|---|---|
| "Case N shows X, expected Y" | Fix only this, rerun case N, then all tests. |
| A feature is missing | Show the change to `plan.md` first (with its four states), build after the OK. |
| A rule changes | Update `brief.md` and `test-cases.md`, then code, then rerun stage 4. |
| A stage was skipped | Go back to stage 2 and list the four states. |
| A fix failed twice | Describe the problem and two options. No code change. |
| "What was built?" | List every rule the app applies and where in the code. |

After any change: rerun the model and code check and update `check-log.md`.
A change after release reopens the release card.
