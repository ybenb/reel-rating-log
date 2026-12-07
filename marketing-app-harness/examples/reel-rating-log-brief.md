# Brief · Reel rating log

Stage 1 of marketing-app-harness. Agreed with the group on 2026-12-07.

## Block 1 · App, user, purpose
- **App:** Reel rating log. Language: English.
- **User:** a member of the Reelcheck team who checks whether AI scores for reels can be trusted before any score is shown to a creator.
- **Purpose:** compare an AI score with a human score per reel, show where they agree, and make sure a person decides where they do not.
- **Autonomy level:** approver. The app calculates; a person signs off every flagged reel. The app never sends anything.

## Block 2 · Input and output
**Input per reel:** title (free text, max 120 chars), AI score (integer 1–10), human score (integer 1–10), optional note (max 200 chars).
Entry by form, by pasting lines (title, AI, human, note; comma, semicolon or tab), by importing a CSV file (header read by column name), or "Load sample data" (10 constructed reels). Max 50 reels. Reels can be edited and deleted (with undo); "Clear all" needs two clicks.

**Output:**
- Agreement: "X of N reels within 1 point" and as %.
- Mean absolute difference (1 decimal).
- Bias: mean of (AI − human); "AI scores higher / lower", or "No clear bias" if |bias| < 0.5.
- Top 3 largest gaps (difference ≥ 2; ties in input order).
- Chart (inline SVG): AI vs human score per reel.
- Verdict for the whole set, plus how many flagged reels a person has reviewed.
- Table with difference, traffic light and **score to creator**; filter by status, sort by gap.
- CSV export incl. reviewed flag and score to creator.

## Block 3 · Rules and refusals
**Traffic light per reel**, d = |AI − human|:
| d | Light | Score to creator |
|---|---|---|
| 0–1 | green "Agree" | AI score |
| 2 | yellow "Look at it" | human score, after a person marked it reviewed |
| ≥ 3 | red "Person decides" | human score, after a person marked it reviewed |

Changing a score of a reviewed reel removes the review mark.

**Verdict for the whole set:**
- fewer than 5 reels → "Too few reels to judge"
- no red and agreement ≥ 80 % → "AI score usable with spot checks"
- more than 20 % red → "Do not pass AI scores on without review"
- otherwise → "Use the AI score with review"

**Refusals** (message next to the field or per line; nothing is added silently):
- score not a whole number 1–10, empty score, empty title
- a 51st reel ("Limit of 50 reels reached")
- import files over 200 KB

**Text is data:** titles, notes, pasted lines and files are shown as plain text, never executed or followed, and never change scores or results. CSV export prefixes cells starting with = + − @ so spreadsheets do not run them.
