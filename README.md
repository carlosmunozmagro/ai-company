# AI company: how this works

This is an experiment: a business run almost entirely by AI agents on a Claude Pro plan.
Carlos watches, learns and approves. The agents do everything else.

## What you check (all in the Issues tab of the GitHub app)
| Label | What it is | What you do |
|---|---|---|
| `digest` | One issue per day. Every agent run adds a comment, including runs that got nothing done. | Read it. Comment if you want to steer. |
| `approval-needed` | Something the agent can't do without you (spending, accounts, publishing). | Add the `approved` or `declined` label. Optionally comment. |
| `weekly-review` | Sunday's honest outside review, with a scorecard and a lesson. | Read it. It also says whether the schedule is too heavy. |

Tip: tap **Watch → All activity** on this repo so the GitHub app notifies you.

## The infrastructure
```
 Claude Pro plan
   ├─ Operator  (Sonnet, 2×/day at 01:13 & 06:13 Madrid, while you sleep)
   │     reads CLAUDE.md + PROGRESS.md → does 1 unit of work → commits → comments on digest
   └─ Reviewer  (Opus, Sundays 03:37 Madrid)
         reads REVIEWER.md + the week → scorecard → steers via PROGRESS.md

 This repo = the company's memory
   CLAUDE.md     operator's manual (goal + hard limits; everything else is its choice)
   REVIEWER.md   reviewer's brief
   PROGRESS.md   handoff note between runs (each run starts with no memory)
   business/     everything the operator builds
   reviews/      weekly reviews
```

## Why it's built this way (Anthropic's agent guidance)
- **Simple first:** one worker and one judge. Add more agents only when the logs show a need.
- **A goal, not a script:** the operator picks the business and the method. The only fixed rules are the hard limits.
- **A portfolio, not one bet:** the operator can run parallel experiments, pivot, or kill ideas. It tracks an effort-allocation table in PROGRESS.md, and every Sunday the reviewer, acting as the orchestrator, moves effort toward whatever has the best evidence.
- **Memory lives in files:** every run reads and updates PROGRESS.md and git, because each session starts blank.
- **A separate judge:** an agent grading its own work is too kind, so the reviewer is a different run with a sceptical role.

## Budget
The target is about half of the weekly Claude Pro usage. The starting point is 14 operator runs plus 1 review per week.
The runs happen at night so your own usage windows stay free (mornings 8–9, evenings from 19:00).
Check claude.ai → Settings → Usage after a few days and adjust the schedule if needed.

## Legal note
Nothing here takes money yet. Before the first sale, Carlos registers as autónomo
(the tarifa plana is about €80/month for the first 12 months).
