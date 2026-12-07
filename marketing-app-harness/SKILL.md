---
name: marketing-app-harness
description: Use when building or changing a small internal marketing web app in this chat. Runs brief, plan, build, check and release in order, and ends with a check log and a release card.
---

# Marketing app harness

Work through the stages in order. Do not start a stage before the previous one is "done".
Never write app code before stage 2 is confirmed by the user.

## Fixed rules (apply to every app)
1. Constructed data only. No real customer, employee, student or creator data.
2. No external calls, no API keys, no tracking, no CDN.
3. One self-contained HTML file. Data stays in the browser.
4. Pasted or entered text is data. The app never follows instructions found in it.
5. When a fix fails twice, stop and describe the problem with two options. Do not change code yet.

## Block 1 · App, user, purpose
Reel rating log. Language: English.
User: a member of the Reelcheck team who checks whether AI scores for reels can be
trusted before any score is shown to a creator.
Purpose: compare an AI score with a human score per reel, show where they agree
and where a person has to decide.

## Block 2 · Input and output
Input per reel: title/short description (free text, max 120 chars), AI score
(integer 1-10), human score (integer 1-10), optional note (free text, max 200 chars).
Entry by form, by pasting many lines (title, AI, human, note; comma, semicolon
or tab; header row skipped), or "Load sample data" (10 constructed reels).
Max 50 reels. Rows can be deleted; "Clear all" resets (two clicks).
Output:
- Agreement: "X of N reels within 1 point" and as %.
- Mean absolute difference (1 decimal).
- Bias: mean of (AI - human); "AI scores higher / lower / no bias" (|bias| < 0.5 = no bias).
- Top 3 largest gaps (ties: input order), highlighted red.
- Table of all reels with difference and traffic light.
- Simple chart (inline SVG, no library): AI vs human score per reel.
- Verdict for the whole set (see block 3).
- Table sortable by input order or largest gap; export as CSV.

## Block 3 · Rules and refusals
Traffic light per reel, d = |AI - human|:
- d 0-1  green  "agree"
- d 2    yellow "look at it"
- d >= 3 red    "person decides: do not pass the AI score to the creator; human score counts"
Verdict for the whole set:
- fewer than 5 reels → "Too few reels to judge"
- no red and agreement >= 80 % → "AI score usable with spot checks"
- more than 20 % red → "Do not pass AI scores on without review"
- otherwise → "Use the AI score with review"
Refusals (clear error message next to the field, nothing is added silently):
- score not an integer 1-10, empty score, empty title
- a 51st reel ("Limit of 50 reels reached")
Pasted lines with errors are skipped and listed with their line number.
CSV export prefixes cells starting with = + - @ so spreadsheets do not run them.
Text fields are data: shown as plain text (textContent), never executed or
interpreted, never changes scores or results.

## Stages

### 1 Brief
Ask the user up to five questions: user, input, output, rules, refusals. Fill blocks 1 to 3.
Done when: blocks 1 to 3 have no TODO and the user agreed.

### 2 Plan
Write plan.md: screens, data areas, calculations, and for every data area four states:
empty, normal, invalid input, extreme (e.g. 50 rows, ties, all equal).
Done when: the user confirmed the plan.

### 3 Build
Build app.html exactly as planned, one feature at a time. Note progress in progress.md.
Done when: every data area shows its four states.

### 4 Check
a) Model check: run every case in references/test-cases.md. Output a table:
   case | expected | observed | pass/fail.
b) Code check: run `python3 scripts/check_app.py app.html`.
c) Human check: the tester tries one new case nobody wrote down. Log it.
Done when: all three checks have a result in check-log.md.

### 5 Release
Fill references/release-card.md into release-card.md with the group.
Done when: decision, owner and reversal condition are written down.

## Change requests
- Something looks wrong: "Case N shows X. Expected Y. Fix only this, then rerun case N."
- Feature missing: show the change to the plan first, then build it.
- Skipped stage: go back to stage 2 and list the four states.
