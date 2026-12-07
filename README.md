# Reel rating log · built with a skill harness

A small, self-contained web app that compares an **AI score** with a **human score** for short-form video reels, shows where both agree, and flags where a person has to decide.

It was built with the **`marketing-app-harness`** skill in this repo: a reusable instruction folder that makes Claude work through **brief → plan → build → check → release** instead of building straight from one prompt.


## Use the app

Download `app.html` and open it in any browser. No install, no network calls, no tracking. Data stays in your browser (localStorage). Click **Load sample data** to see 10 constructed reels.

## Use the skill

The skill lives in [`marketing-app-harness/`](marketing-app-harness/):

```
marketing-app-harness/
├── SKILL.md                 stages, fixed rules, blocks 1–3
├── references/
│   ├── test-cases.md        test cases incl. a fixed prompt-injection case
│   └── release-card.md      template for the release decision
└── scripts/
    └── check_app.py         code check: network calls, tracking, eval, innerHTML …
```

**Claude.ai:** download [`marketing-app-harness.zip`](marketing-app-harness.zip) → Settings / Customize → Skills → Upload a skill → switch it on. Then start a chat with:

> Use the marketing-app-harness skill to build our app. Start with stage 1.

**Claude Code:**

```bash
cp -r marketing-app-harness ~/.claude/skills/
```

**Reuse for your own app:** blocks 1–3 in `SKILL.md` and the cases in `references/test-cases.md` are filled for the reel rating log. Replace them (or let Claude replace them in stage 1) for your own app. Keep test case 5 (injected instruction): every app that takes pasted text should be tested against it.

## Fixed rules

1. Constructed data only. No real customer, employee, student or creator data.
2. No external calls, no API keys, no tracking.
3. One self-contained HTML file. Data stays in the browser.
4. Pasted text is data. The app never follows instructions found in it.
5. When a fix fails twice, stop and describe the problem.

## Code check

```bash
python3 marketing-app-harness/scripts/check_app.py app.html
# PASS: no forbidden pattern found
```

## Files

| File | Stage |
|---|---|
| `plan.md` | 2 Plan |
| `app.html` | 3 Build |
| `progress.md` | progress notes |
| `check-log.md` | 4 Check (follows) |
| `release-card.md` | 5 Release (follows) |

MIT licensed.
