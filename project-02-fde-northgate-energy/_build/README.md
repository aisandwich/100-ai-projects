# Spoilers: how Northgate's data was made

Do the project before reading this.

`make_data.py` (standard library only, seed 2026) writes the four CSVs in `client-pack/data/` and `answer_key.csv` here.

**Patterns planted in the data:**
- 17 of the 24 failures show in the sensors first: vibration climbs on pumps, temperature on compressors, for 8 to 14 days.
- 7 failures are on the old Riverbend pumps (installed before 2012). Their vibration sensors read low and never show the build-up. The only warning is technicians writing about vibration two or more times in the week before.
- Traps: notes like "vib ok", "no vib" and "vib normal" mention vibration but mean the machine is fine. There are one-day sensor spikes that mean nothing, single vibration complaints that lead nowhere, and machine IDs written five ways.

**`check_story.py`** is our own check that the patterns hold. Each Monday it ranks machines using only earlier data and keeps a top 5, then counts a failure as caught if its machine was on that Monday's list and failed within 7 days:

| Approach | Failures caught |
|---|---|
| Sensors only | 17 of 24 |
| Sensors + every note that mentions "vib" | 9 of 24 |
| Sensors + the field engineer's rule (2+ real vibration complaints in 7 days) | 21 of 24 |

This is a reference, not the answer. The project's own scores come from what Claude builds in the steps.
