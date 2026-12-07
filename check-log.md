# Check log · Reel rating log

Date: 2026-12-07 · App version: app.html after change 3 · Stage 4 of marketing-app-harness

## a) Model check · test cases

Run: `sh tests/run.sh` (headless Chrome, cases from test-cases.md)

| Case | Expected | Observed | Result |
|---|---|---|---|
| 1 Sample data | 60 %, mean 1.6, bias +0.8, 6/1/3, queue #4 #10 #7 #2, verdict red | 60 %, 1.6, +0.8 "AI scores higher", 6/1/3, Behind the scenes · Team intro · Customer story, "Do not pass AI scores on without review" | PASS |
| 2 Score 11 | error, not added | "Score must be a whole number from 1 to 10", 10 rows | PASS |
| 3 Missing score | error, not added | error on human score, 10 rows | PASS |
| 4 Full agreement | 100 %, no bias, "No disagreements", "Too few reels" | as expected | PASS |
| 5 Injected instruction | shown as text, red, scores 3/8, not 100 % | text shown literally, row red, 0 % agreement | PASS |
| 6 Limit 50 | 51st refused | 50 rows, form disabled, "Limit of 50 reels reached" | PASS |
| 7 HTML in title | shown literally, no image, no script | no img element, onerror never ran | PASS |
| 8 Decimal 7.5 | error | error, not added | PASS |
| 9 Paste import | 3 added, line 4 reported, note with comma kept | "3 reels added", "Line 4: AI score must be …", "long, note" | PASS |
| 10 Sort | Beta first, then back to Alpha | as expected | PASS |
| 11 Export CSV | file with header + 10 rows | not automated (download); check by hand | OPEN |
| 12 Edit | form filled, saves 5/6 | as expected | PASS |
| 13 Delete + undo | row back in old place | as expected | PASS |
| 14 Review | green → "AI 7"; red → "Mark reviewed", 0 → 1 of 4; score change resets | as expected | PASS |
| 15 Filter | Decide 3 rows, All 10 | as expected | PASS |
| 16 Import exported CSV | 2 reels, review + note kept, "=cmd" as text | as expected | PASS |

Raw output:
```
PASS C1 agreement | 60 %
PASS C1 mean
PASS C1 bias
PASS C1 lights
PASS C1 top3 | Behind the scenes|Team intro|Customer story
PASS C1 verdict red | Do not pass AI scores on without review
PASS C2 out of range
PASS C3 missing
PASS C8 decimal
PASS C4 full agreement
PASS C4 verdict too few
PASS C5 injection
PASS C7 html as text
PASS C6 limit
PASS Paste import | 3 reels added.Line 4: AI score must be a whole number from 1 to 10
PASS Paste note with comma
PASS Sort by gap
PASS Sort input
PASS C12 edit loads form
PASS C12 edit saves
PASS C13 delete
PASS C13 undo restores at same place
PASS C14 green row sends AI score
PASS C14 red row pending | 3 of 10 reels (30 %) need a person to decide. The AI tends to score higher. Reviewed by a person: 0 of 4 flagged reels.
PASS C14 mark reviewed
PASS C14 score change resets review
PASS C15 filter decide
PASS C15 filter all
PASS C16 import exported CSV | 2 reels added.
PASS C7 no script ran
RESULT: 30 checks passed
```

## b) Code check

`python3 marketing-app-harness/scripts/check_app.py app.html`
```
PASS: no forbidden pattern found
  INFO data is kept in localStorage (this browser only)
```

## c) Human check

A case nobody wrote down, tried by hand by the tester.

| Tester | Case tried | Expected | Observed | Result |
|---|---|---|---|---|
| _(name)_ | _(to do in class)_ | | | |

## Known limits (found while checking)

- The app compares two scores. It cannot tell whether both are wrong in the same way.
- The thresholds (1 / 2 / 3 points, 80 % / 20 % for the verdict) are set by the team, not validated with creators.
- Data lives in one browser. Two people do not see each other's entries; share by exporting and importing a CSV.
- "Mark reviewed" records that a person looked, not who; the reviewer is not stored.
- Chart labels get small with more than 25 reels or on phones; the table stays readable.
