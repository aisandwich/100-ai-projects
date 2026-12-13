# Project 2 of 100: Forward Deployed Engineer at Northgate Energy

**Role:** Forward Deployed Engineer (FDE)
**Client:** Northgate Energy, an oil and gas operator *(fictional)*
**The question:** *Which machines will fail next week?*

A Forward Deployed Engineer goes into a client's business, works out the real problem, and ships an AI solution that people actually use. This project walks you through that job step by step, on a client that behaves like a real one: vague requests, three people with different views, messy data, and one crucial rule that lives only in an engineer's head.

## What's in the client pack
Everything a real client would hand you on day one, in [`client-pack/`](client-pack/):
- [`company_brief.md`](client-pack/company_brief.md): who Northgate is, the sites, what downtime costs
- [`interviews/`](client-pack/interviews/): the Head of Operations, the Senior Field Engineer and the IT Lead
- [`data/`](client-pack/data/): the equipment register, 26 weeks of sensor readings, 1,157 technician notes and the failure log

**Read the interviews before you touch the data.** That's the first lesson.

## The FDE steps
1. **Find the real problem.** Turn "we want AI" into one measurable goal.
2. **Understand the business.** What a breakdown costs, who decides, what people will actually use.
3. **Understand the data.** What's where, and what's messy.
4. **Build a first version fast.** Rank the machines most likely to fail next week.
5. **Test it against what really happened.** Score it on the failure log.
6. **Bring in the expert's knowledge.** Turn what the field engineer said into a rule, and re-run.
7. **Put it where people work.** A 6 am message: five machines, and why.

## What happened when we ran it (Claude, Pro plan, Opus 5.5)
We gave Claude the brief and interviews first, then the data. These are the real results from that run. The four prompts, word for word, are in [prompts.md](prompts.md).

**Step 1, requirements.** Before seeing any data, Claude picked out the field engineer's rule from his interview: Riverbend's old pump sensors read low, and two vibration notes in a week means the problem is real.

**Step 2, data map.** Claude checked every interview claim against the data and pushed back on three:
- "Vib ok" notes are 29% of the log, not half. But they are 90% of all notes that mention vibration, so a simple keyword search would flag ten times too many machines.
- On the old Riverbend pumps the notes give only 0 to 6 days of warning. A Monday-only list misses most of them.
- Repair notes ("bearing replaced") come after a failure and would leak the answer into any test, so they must be dropped.

**Step 3, build and test.** Claude wrote `risk_agent.py` and backtested it on May to October, using only data available at each run:

| Version | Failures caught (of 24) | False alarms | Machine checks in 6 months |
|---|---|---|---|
| 1. Sensors only, Monday list | 17 | 13 of 30 alerts | 39 |
| 2. Sensors + the engineer's rule, Monday list | 20 | 15 of 35 | 44 |
| 3. Same signals, daily 6 am list | 23 | 31 of 54 | 293 |
| **4. Monday list + midweek alert for the old Riverbend pumps** | **22** | **14 of 36** | **49** |

Version 4 is the one an FDE takes to the client: nearly everything the noisy daily list catches, with half its false alarms.

**Step 4, the message.** What the Riverbend supervisor would have got on Monday 10 August, three days before P-14 failed:

> **Riverbend: machines to check, Mon 10 Aug**
> 1. **P-14** (pump, criticality A). Technicians logged vibration twice in 7 days: "shaking more than usual" on Fri 7 Aug and "vib high again" on Sat 8 Aug. Its vibration sensor reads low because it missed the 2024 recalibration, so go by the notes, not the sensor.
>
> No other Riverbend machine is showing a warning this week.

**Claude's own caveat:** these are in-sample results. The thresholds came from the same six months, so expect somewhat worse on new data. Test on November before rollout.

## How the data was made
Northgate's data is simulated by [`_build/make_data.py`](_build/make_data.py) with a fixed seed, so anyone can recreate it exactly. **Spoiler warning:** that folder explains the patterns hidden in the data. Do the project first.

---
Made by [Ramayai](https://ramayai.com), an AI school for people who want to build real things with AI.
