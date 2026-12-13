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

The prompts for each step, the code Claude wrote, and the real scores are added as the project is run.

## How the data was made
Northgate's data is simulated by [`_build/make_data.py`](_build/make_data.py) with a fixed seed, so anyone can recreate it exactly. **Spoiler warning:** that folder explains the patterns hidden in the data. Do the project first.

---
Made by [Ramayai](https://ramayai.com), an AI school for people who want to build real things with AI.
