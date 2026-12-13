# The prompts

These are the four prompts we gave Claude (claude.ai, Pro plan, Opus 5.5), word for word, in one chat.
Paste them in order. Each one builds on what Claude produced in the step before.

What Claude produced in response is summarised in the [README](README.md#what-happened-when-we-ran-it-claude-pro-plan-opus-55).
Your run will not match ours word for word, but the findings should be the same. If they aren't, that's worth
looking into.

## Step 1: requirements, before any data

Attach `client-pack/company_brief.md` and the three files in `client-pack/interviews/`.

```
I'm a Forward Deployed Engineer starting a two-week engagement with Northgate Energy. Attached: the company brief and my three stakeholder interviews. Before I touch any data, write a one-page requirements doc: the real problem in one sentence, how we'll measure success, who uses the output and how, the constraints, and anything in the interviews I must not miss. Keep it short.
```

**What to check:** did it find the field engineer's rule (two vibration notes on one pump in a week) and the
Riverbend sensor problem? Those come only from the interviews.

## Step 2: the data map

Attach the four files in `client-pack/data/`.

```
IT just sent the four data exports. Before building anything, explore them: what each file holds, how they join, what's messy, and check the claims from the interviews against the data. Is the pre-2012 Riverbend sensor problem actually visible? Do the notes really say 'vib ok' that often? Write it up as a short data map.
```

**What to check:** does it push back on anything the interviews claimed? An FDE trusts people and checks the data.

## Step 3: build it and test it honestly

```
Good. Now build it and test it honestly. Write one Python script, risk_agent.py, that ranks machines and gives each a plain-English reason. Backtest it on May to October using only data available at each run time, and never use repair notes. Score: a failure counts as caught if its machine was on the list in the 7 days before it failed. Compare three versions: (1) sensors only, Monday list, top 5 per site; (2) sensors plus the engineer's two-notes rule, Monday list; (3) the same signals as a daily 6 am list. For each, show how many of the 24 failures it caught, how many days of warning, and how many false alarms. Show the results in a small chart and keep the summary short.
```

**What to check:** "using only data available at each run time" and "never use repair notes" stop the test
from cheating. Repair notes are written after a failure, so they leak the answer.

## Step 4: the compromise, and the message

```
Let's test your compromise, since it's what I'd take to the Head of Operations: the Monday list, plus a midweek alert only when the notes rule fires on a pre-2012 Riverbend pump. Backtest it the same way and add it to the table. Then write the actual 6 am message the Riverbend supervisor would get on his phone on the Monday before P-14 failed in August: short, five machines max, each with its reason.
```

**What to check:** the message should be something a supervisor can act on at 6 am, with a reason for each
machine. A risk score on its own isn't enough.
