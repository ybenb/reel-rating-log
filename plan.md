# Plan · Reel rating log (stage 2)

One file: app.html (HTML + CSS + JS inline, no library, no network). English UI.

## Screen (one page, top to bottom)
1. Header: "Reel rating log" + one-line explanation + note "Constructed data only".
2. Entry form: Title, AI score, Human score, Note, [Add reel]. Buttons: [Load sample data] [Clear all].
3. Summary cards: Agreement · Mean difference · Bias · Traffic-light counts.
4. Top 3 gaps (red list).
5. Chart: per reel two bars/dots (AI vs human), inline SVG.
6. Table: # · Title · AI · Human · d · light · note · [delete].

## Data areas and their four states
| Area | Empty | Normal | Invalid input | Extreme |
|---|---|---|---|---|
| Form | blank, button active | values entered | inline error, nothing added | 50 reels: form disabled, message |
| Summary | "Add reels to see results" | figures | unchanged | all equal → 100 %, "no bias" |
| Top 3 | hidden/"No reels yet" | 3 red items | unchanged | no gaps ≥2 → "No disagreements"; <3 reels → shows what exists |
| Chart | placeholder text | bars per reel | unchanged | 50 reels: readable (thin bars, labels by #) |
| Table | "No reels yet" | rows | unchanged | long titles truncated with full text on hover; HTML shown as text |

## Calculations
d = |AI − human|; agreement = count(d ≤ 1); mean = avg(d); bias = avg(AI − human), |bias| < 0.5 → "no bias".
Top 3 = sort by d desc, ties by input order, only d ≥ 2.

## Safety
All text inserted with textContent. Integers 1–10 only. Data kept in memory (optionally localStorage, same browser).

## Change 1 (2026-12-07, requested by the group)
- Verdict box under the summary (rule in SKILL.md block 3).
- "Paste many reels at once": bulk entry from CSV/spreadsheet, per-line error report.
- Table: sort by input order / largest gap; Export CSV (formula-safe).
- Favicon, live regions for errors (screen readers).
Four states: verdict empty / normal / – / "too few reels"; paste empty / ok / line errors / limit reached.

## Change 2 (2026-12-07, requested by the group)
- Edit a reel (✎ in the table, "Save changes" / "Cancel editing", Esc cancels).
- Delete shows a message with "Undo" (6 s).
- Phone layout (≤ 560 px), print view without form and buttons.
- Tests saved in tests/ (run with `sh tests/run.sh`).

## Change 3 (2026-12-07, requested by the group)
- "To creator" column: green → AI score; yellow/red → "Mark reviewed", then human score. Score change removes the mark. Verdict shows "Reviewed by a person: x of y".
  Four states: no flagged reels · pending · reviewed · score changed after review.
- Filter All / Agree / Look / Decide (empty filter → "No reels with this status").
- Import CSV file; header read by column name, so exports can be imported again (max 200 KB).
- Brief moved to brief.md, test cases to test-cases.md (the skill is now generic).

## Change 4 (2026-12-07, requested by the group): redesign
- Sky-blue band with the verdict as headline and four key figures (agreement, mean gap, AI bias, reviewed), plus the agree/look/decide split.
- Dumbbell chart drawn at real width (redraws on resize): AI dot, human ring, orange line for gaps of 3+, gap value at the row end; equal scores shown as dot in ring.
- "Largest gaps" became "Needs a person first": every flagged reel, largest gap first, with its review button.
- Entry as one strip; table stacks into cards on phones; dark mode follows the system; 44 px touch targets.
- No web fonts (system UI), so the app still makes no network calls.
