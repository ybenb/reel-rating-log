# Release card · Reel rating log

> **Draft.** Decision, owner and reversal condition are confirmed by the group in class.

| Field | Entry |
|---|---|
| App | Reel rating log: compares AI score and human score per reel, flags where a person decides |
| Decision | **Re-scope**: release to the Reelcheck project team only, not to creators or other teams |
| Users on Monday | The three members of the Reelcheck team, for four weeks (until the W14 presentation and the review date) |
| Evidence | Model check 15 of 16 cases PASS (30 automated checks; case 11 export by hand) · code check PASS · human check: _(to fill in class)_ |
| Known failure | The app only compares two scores; if AI and human are wrong in the same way, it shows "Agree". Thresholds are our own choice, not validated with creators. Data stays in one browser. |
| Owner | _(name)_ answers for results; the team member who changes the rules reruns `sh tests/run.sh` and the code check |
| Reversal condition | Withdraw if a creator disputes a score the app marked green, or if any check fails after a change |
| Review date | 04.01.2027 |

## Why not ship, why not stop

- **Not ship:** no human check result yet, thresholds untested with real creators, no shared data.
- **Not stop:** all automated checks pass, the app uses constructed data only, and no flagged reel reaches a creator before a person marked it reviewed.
