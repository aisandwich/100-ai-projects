# Northgate Energy: company brief

*Northgate Energy, its sites, people and data are fictional. They were made for this project so you can practise the work of a Forward Deployed Engineer on something that behaves like a real client.*

## Who they are
Northgate Energy is a mid-size oil and gas operator. It runs three onshore field sites that move crude and gas from wells to a coastal export terminal.

| Site | What happens there |
|---|---|
| North Field | The largest producing site. Crude transfer pumps. |
| Riverbend | The oldest site, running since 2004. Pumps and gas compressors. |
| Coastal Terminal | Storage and export. The most expensive site to stop. |

## The equipment
60 machines across the three sites:
- **40 centrifugal pumps** (`P-01` to `P-40`)
- **20 gas compressors** (`C-01` to `C-20`)

Each machine has a criticality rating: **A** stops production when it fails, **B** reduces it, **C** has a standby.

## The problem, in the client's words
> "Between May and October we had 24 unplanned breakdowns. Every one of them stopped or slowed a site. We lost about ₹7.2 crore of production. Our people write everything down. Somehow we still don't see it coming."
> Head of Operations

## What a day of lost production costs
| Site | Lost production per day |
|---|---|
| North Field | ₹14 lakh |
| Riverbend | ₹9 lakh |
| Coastal Terminal | ₹18 lakh |

## What you've been given
| File | What it is |
|---|---|
| `interviews/01_head_of_operations.md` | What the business wants |
| `interviews/02_senior_field_engineer.md` | How the machines and the people really work |
| `interviews/03_it_lead.md` | Where the data lives and what's wrong with it |
| `data/equipment.csv` | The 60 machines: site, model, install year, criticality |
| `data/sensor_readings.csv` | Daily vibration (mm/s) and temperature (°C) per machine, May to October 2026 |
| `data/maintenance_notes.csv` | 1,151 notes written by field technicians |
| `data/failure_log.csv` | The 24 breakdowns: when, how long, why, what it cost |

## Your engagement
You are the Forward Deployed Engineer. You have two weeks on site.
