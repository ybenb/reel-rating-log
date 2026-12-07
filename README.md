# Reel rating log

**Can you trust the AI score of a reel before you show it to a creator?**
This small web app puts the AI score and a human score side by side, shows where both agree, and flags the reels where a person has to decide.

It was built with **`marketing-app-harness`**, a Claude skill included in this repo. The skill makes Claude work in five stages (**brief → plan → build → check → release**) instead of building an app straight from one prompt. You can use it for your own small marketing apps.

![Reel rating log with sample data: the verdict "Do not pass AI scores on without review", key figures, a dumbbell chart of AI vs human scores and the review queue](docs/screenshot.png)

<table><tr>
<td width="34%"><img src="docs/screenshot-phone.png" alt="The app on a phone: verdict, figures, chart and review queue stacked"></td>
<td width="66%"><img src="docs/screenshot-dark.png" alt="The app in dark mode"></td>
</tr><tr>
<td align="center">Phone</td><td align="center">Dark mode (follows the system setting)</td>
</tr></table>

---

## The app

**▶ Live demo: [ybenb.github.io/reel-rating-log/app.html](https://ybenb.github.io/reel-rating-log/app.html)**

Or download [`app.html`](app.html) and open it in a browser. There is nothing to install and no server. Click **Load sample data** to see 10 constructed reels.

| What you enter | What you get |
|---|---|
| Per reel: title, AI score (1–10), human score (1–10), optional note | **Agreement**: share of reels within 1 point |
| One by one, pasted from a spreadsheet, or as a CSV file | **Mean difference** and **AI bias** (does the AI score higher or lower?) |
| Edit (✎) or delete (with undo) any reel | **Traffic light** per reel and a **review queue**, largest gaps first |
| **Mark reviewed** for every flagged reel | **Score to creator**: which score may be shown, and only after review |
| | A **verdict** as the headline and a dumbbell chart of both scores per reel |
| | Filter by status, sort by gap, CSV export and re-import, print view, phone layout, dark mode |

### Traffic light

| Difference | Status | Score to creator |
|---|---|---|
| 0–1 | 🟢 Agree | the AI score |
| 2 | 🟡 Look at it | the human score, after a person clicked **Mark reviewed** |
| 3 or more | 🔴 Person decides | the human score, after a person clicked **Mark reviewed** |

If a score changes after review, the review mark is removed. The verdict shows how many flagged reels a person has reviewed.

### Verdict

| Condition | Verdict |
|---|---|
| fewer than 5 reels | Too few reels to judge |
| no red reel and ≥ 80 % agreement | AI score usable with spot checks |
| more than 20 % red reels | Do not pass AI scores on without review |
| everything else | Use the AI score with review |

### Privacy and safety

- One self-contained HTML file. No network calls, no tracking, no libraries, no API keys.
- Data stays in your browser (`localStorage`). **Clear all** removes it.
- All entered, pasted and imported text is shown as plain text. Instructions or HTML inside it are never run. Test cases 5 and 7 check this.
- CSV export guards against spreadsheet formula injection.
- Use constructed or anonymised data only.

---

## The skill: `marketing-app-harness`

A skill is a folder of instructions that Claude loads when a task matches. This one turns "build me an app" into a process with checks, stops for the user at each gate, and a release decision. It is generic: the reel rating log is the worked example.

```
marketing-app-harness/
├── SKILL.md                       process: stages, gates, fixed rules, build rules, change requests
├── references/                    templates Claude fills in your project folder
│   ├── brief-template.md          the five questions + blocks 1–3
│   ├── test-cases-template.md     app cases + fixed safety cases (injection, HTML, invalid, extreme, export)
│   ├── plan-template.md           screen, data areas, four states per area
│   ├── tests-template.js          browser test skeleton (PASS/FAIL lines)
│   ├── check-log-template.md      model, code and human check
│   └── release-card.md            decision, owner, reversal condition
├── scripts/
│   ├── check_app.py               code check: network, tracking, secrets, unsafe HTML, code from text, one file
│   └── run_browser_tests.sh       runs tests in headless Chrome against a copy of the app
└── examples/                      the filled brief and test cases of the reel rating log
```

### The five stages

| Stage | Claude does | Writes | Done when |
|---|---|---|---|
| 1 Brief | asks up to five questions (user, input, output, rules, refusals), proposes answers | `brief.md`, `test-cases.md` | no TODO left, the user agrees → **stop** |
| 2 Plan | screen, data areas, calculations; four states per area: empty, normal, invalid, extreme | `plan.md` | the user confirms → **stop** |
| 3 Build | one HTML file, one feature at a time | `app.html`, `progress.md` | every data area shows its four states |
| 4 Check | model check (browser tests), code check (script), human check (one new case) | `tests/app-tests.js`, `check-log.md` | all three have a result |
| 5 Release | drafts the card, offers ship / re-scope / stop; **the user decides** | `release-card.md` | decision, owner, reversal condition confirmed → **stop** |

### Fixed rules for every app

1. Constructed data only. No real customer, employee, student or creator data.
2. No external calls, no API keys, no tracking, no CDN, no libraries.
3. One self-contained HTML file. Data stays in the browser.
4. Entered, pasted or imported text is data. The app never follows instructions found in it.
5. When a fix fails twice, stop and describe the problem with two options.

### Install

**Claude.ai**
1. Download [`marketing-app-harness.zip`](marketing-app-harness.zip).
2. Turn on *Code execution and file creation* in Settings.
3. Upload the ZIP under Customize → Skills → Upload a skill, then switch the skill on.
4. Start a new chat:
   > Use the marketing-app-harness skill to build our app: <one sentence>. Start with stage 1.

No skill upload in your plan? Create a Project and paste `SKILL.md` into its instructions.

**Claude Code**
```bash
git clone https://github.com/ybenb/reel-rating-log.git
cp -r reel-rating-log/marketing-app-harness ~/.claude/skills/
```
Then, in an empty project folder: *"Use the marketing-app-harness skill to build …"*.

### Use the scripts on any app

```bash
python3 marketing-app-harness/scripts/check_app.py app.html          # add --json for machine output
sh marketing-app-harness/scripts/run_browser_tests.sh app.html tests/app-tests.js
```

Ideas for apps: a campaign-brief checker for house rules, a synthetic persona panel check, a UTM link builder with naming rules, a giveaway rules checker.

### Change requests

| Situation | Prompt |
|---|---|
| Something looks wrong | `Case 3 shows X. Expected Y. Fix only this, then rerun case 3.` |
| A feature is missing | `Add Z. Show me the change to the plan first, then build it.` |
| A rule changes | `Change rule R in brief.md and test-cases.md first, then the code, then rerun stage 4.` |
| Claude skipped a stage | `Stop. Go back to stage 2 of the harness and list the four states.` |
| A fix failed twice | `Describe the problem and two options. Do not change code yet.` |
| Unsure what was built | `List every rule the app applies and where in the code.` |

---

## Checks

```bash
python3 marketing-app-harness/scripts/check_app.py app.html
# PASS: no forbidden pattern found
```

```bash
sh tests/run.sh
# RESULT: 30 checks passed
```

The runner loads [`tests/app-tests.js`](tests/app-tests.js) into a copy of the app in headless Chrome. It covers the cases in [`test-cases.md`](test-cases.md): sample results, invalid scores, full agreement, prompt injection, the 50-reel limit, HTML in titles, decimals, paste import, sorting, editing, undo, review before a score goes to the creator, filters and CSV re-import. Case 11 (CSV download) is checked by hand.

Results and known limits: [`check-log.md`](check-log.md). Release decision: [`release-card.md`](release-card.md).

## Files

| File | Stage |
|---|---|
| [`marketing-app-harness/`](marketing-app-harness/) | the skill |
| [`brief.md`](brief.md) | 1 Brief: user, input, output, rules |
| [`test-cases.md`](test-cases.md) | 1 Brief, grows with each change |
| [`plan.md`](plan.md) | 2 Plan, incl. changes 1–3 |
| [`app.html`](app.html) | 3 Build |
| [`progress.md`](progress.md) | progress notes |
| [`tests/`](tests/) | 4 Check: automated test cases |
| [`check-log.md`](check-log.md) | 4 Check: model, code and human check |
| [`release-card.md`](release-card.md) | 5 Release (draft until confirmed in class) |

## License

[MIT](LICENSE)
