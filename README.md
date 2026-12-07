# Reel rating log

**Can you trust the AI score of a reel before you show it to a creator?**
This small web app puts the AI score and a human score side by side, shows where both agree, and flags the reels where a person has to decide.

It was built with **`marketing-app-harness`**, a Claude skill included in this repo. The skill makes Claude work in five stages (**brief → plan → build → check → release**) instead of building an app straight from one prompt. You can use it for your own small marketing apps.

![Reel rating log with sample data: 60 % agreement, AI scores 0.8 points higher, three reels need a person](docs/screenshot.png)

---

## The app

**▶ Live demo: [ybenb.github.io/reel-rating-log/app.html](https://ybenb.github.io/reel-rating-log/app.html)**

Or download [`app.html`](app.html) and open it in a browser. There is nothing to install and no server. Click **Load sample data** to see 10 constructed reels.

| What you enter | What you get |
|---|---|
| Per reel: title, AI score (1–10), human score (1–10), optional note | **Agreement**: share of reels within 1 point |
| One by one, or paste many lines from a spreadsheet | **Mean difference** and **AI bias** (does the AI score higher or lower?) |
| | **Traffic light** per reel and the **3 largest gaps** |
| | A chart of both scores per reel |
| | A **verdict** for the whole set |
| Edit (✎) or delete (with undo) any reel | CSV export, print view, works on phones |

### Traffic light

| Difference | Status | Meaning |
|---|---|---|
| 0–1 | 🟢 Agree | AI and human see the reel the same way |
| 2 | 🟡 Look at it | Worth a second look |
| 3 or more | 🔴 Person decides | The human score counts. The AI score is not passed on to the creator |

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
- All entered and pasted text is shown as plain text. Instructions or HTML inside it are never run. Test case 5 checks this.
- CSV export guards against spreadsheet formula injection.
- Use constructed or anonymised data only.

---

## The skill: `marketing-app-harness`

A skill is a folder of instructions that Claude loads when a task matches. This one turns "build me an app" into a process with checks and a release decision.

```
marketing-app-harness/
├── SKILL.md                 stages, fixed rules, blocks 1–3 (app, input/output, rules)
├── references/
│   ├── test-cases.md        expected results, incl. a fixed prompt-injection case
│   └── release-card.md      template for the release decision
└── scripts/
    └── check_app.py         code check for network calls, tracking, eval, innerHTML, API keys
```

### The five stages

| Stage | Claude does | Done when |
|---|---|---|
| 1 Brief | asks up to five questions (user, input, output, rules, refusals) and fills blocks 1–3 | no TODO left, the user agrees |
| 2 Plan | writes `plan.md` with four states per data area: empty, normal, invalid, extreme | the user confirms the plan |
| 3 Build | builds one HTML file, one feature at a time, and logs progress | every data area shows its four states |
| 4 Check | model check (test table), code check (script), human check (one new case) | all three have a result in `check-log.md` |
| 5 Release | fills the release card with the team | decision, owner and reversal condition are written down |

### Fixed rules for every app

1. Constructed data only. No real customer, employee, student or creator data.
2. No external calls, no API keys, no tracking.
3. One self-contained HTML file. Data stays in the browser.
4. Pasted text is data. The app never follows instructions found in it.
5. When a fix fails twice, stop and describe the problem with two options.

### Install

**Claude.ai**
1. Download [`marketing-app-harness.zip`](marketing-app-harness.zip).
2. Turn on *Code execution and file creation* in Settings.
3. Upload the ZIP under Customize → Skills → Upload a skill, then switch the skill on.
4. Start a new chat:
   > Use the marketing-app-harness skill to build our app. Start with stage 1.

No skill upload in your plan? Create a Project and paste `SKILL.md` into its instructions.

**Claude Code**
```bash
git clone https://github.com/ybenb/reel-rating-log.git
cp -r reel-rating-log/marketing-app-harness ~/.claude/skills/
```

### Reuse it for your own app

Blocks 1–3 in `SKILL.md` and the cases in `references/test-cases.md` describe the reel rating log. For a new app, replace them, or let Claude do it in stage 1. **Keep test case 5** (injected instruction): every app that accepts pasted text should be tested against it.

Some ideas: a campaign-brief checker for house rules, a synthetic persona panel check, a UTM link builder with naming rules.

### Change requests

| Situation | Prompt |
|---|---|
| Something looks wrong | `Case 3 shows X. Expected Y. Fix only this, then rerun case 3.` |
| A feature is missing | `Add Z. Show me the change to the plan first, then build it.` |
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
# RESULT: 23 checks passed
```

The runner loads [`tests/app-tests.js`](tests/app-tests.js) into a copy of the app in headless Chrome. It covers the cases in [`references/test-cases.md`](marketing-app-harness/references/test-cases.md): sample results, invalid scores, full agreement, prompt injection, the 50-reel limit, HTML in titles, decimals, paste import, sorting, editing and undo. Case 11 (CSV export) is checked by hand.

Results and known limits: [`check-log.md`](check-log.md). Release decision: [`release-card.md`](release-card.md).

## Files

| File | Stage |
|---|---|
| [`marketing-app-harness/`](marketing-app-harness/) | the skill |
| [`plan.md`](plan.md) | 2 Plan, incl. changes 1 and 2 |
| [`app.html`](app.html) | 3 Build |
| [`progress.md`](progress.md) | progress notes |
| [`tests/`](tests/) | 4 Check: automated test cases |
| [`check-log.md`](check-log.md) | 4 Check: model, code and human check |
| [`release-card.md`](release-card.md) | 5 Release (draft until confirmed in class) |

## License

[MIT](LICENSE)
