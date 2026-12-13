"""Generate the Northgate Energy client pack data.

Northgate Energy is fictional. This script makes four CSVs that look like what
a real operator would hand a Forward Deployed Engineer on day one, with real,
checkable patterns planted in them:

  1. Most failures show up in the sensors first: vibration (pumps) or
     temperature (compressors) climbs for 8-14 days before the breakdown.
  2. Some failures do NOT show in the sensors. The old Riverbend pumps
     (installed before 2012) have vibration sensors that under-read. For those,
     the only warning is technicians writing about vibration in their notes,
     two or more times in the week before.
  3. Traps: notes like "vib ok" or "no vibration" mention vibration but mean
     the opposite; single-day sensor spikes that mean nothing; machine IDs
     written five different ways.

Standard library only. Same seed, same files.
"""
import csv
import os
import random
from datetime import date, timedelta

SEED = 2026
rng = random.Random(SEED)

OUT = os.path.join(os.path.dirname(__file__), "..", "client-pack", "data")
SOLUTION = os.path.join(os.path.dirname(__file__), "answer_key.csv")
os.makedirs(OUT, exist_ok=True)

START = date(2026, 5, 4)          # a Monday
DAYS = 26 * 7                     # 26 weeks, to 31 Oct 2026
dates = [START + timedelta(d) for d in range(DAYS)]

SITES = {"NF": "North Field", "RB": "Riverbend", "CT": "Coastal Terminal"}
TECHS = {"NF": ["AK", "SM", "VR"], "RB": ["DR", "PN", "JT"], "CT": ["LM", "HS", "RK"]}

# ---------------------------------------------------------------- equipment
machines = []
for i in range(1, 41):
    site = ["NF", "RB", "CT"][(i - 1) % 3]
    year = rng.randint(2006, 2023)
    if site == "RB":
        # even tags are the old pumps with bad sensors; odd tags came after 2012
        year = rng.randint(2004, 2011) if i % 2 == 0 else rng.randint(2012, 2023)
    machines.append({
        "machine_id": f"P-{i:02d}", "type": "Centrifugal pump", "site": SITES[site],
        "site_code": site, "model": rng.choice(["KV-300", "KV-450", "Orion 80", "Orion 120"]),
        "installed_year": year, "criticality": rng.choice(["A", "A", "B", "B", "C"]),
    })
for i in range(1, 21):
    site = ["NF", "RB", "CT"][(i - 1) % 3]
    machines.append({
        "machine_id": f"C-{i:02d}", "type": "Gas compressor", "site": SITES[site],
        "site_code": site, "model": rng.choice(["TX-2", "TX-4", "Meridian 9"]),
        "installed_year": rng.randint(2008, 2022), "criticality": rng.choice(["A", "B"]),
    })
by_id = {m["machine_id"]: m for m in machines}

def old_riverbend_pump(m):
    return m["site_code"] == "RB" and m["type"] == "Centrifugal pump" and m["installed_year"] < 2012

# ---------------------------------------------------------------- failures
# kind: "sensor_vib" | "sensor_temp" | "notes_only"
old_rb = [m["machine_id"] for m in machines if old_riverbend_pump(m)]
pumps = [m["machine_id"] for m in machines if m["type"] == "Centrifugal pump" and not old_riverbend_pump(m)]
comps = [m["machine_id"] for m in machines if m["type"] == "Gas compressor"]

plan = ([("sensor_vib", rng.choice(pumps)) for _ in range(13)]
        + [("sensor_temp", rng.choice(comps)) for _ in range(4)]
        + [("notes_only", rng.choice(old_rb)) for _ in range(7)])

failures = []
busy = {}  # machine -> list of (from_day, to_day) already used
for kind, mid in plan:
    for _ in range(200):
        day = rng.randint(21, DAYS - 3)
        lead = rng.randint(8, 14)
        down = rng.randint(1, 4)
        span = (day - lead - 10, day + down + 10)
        if all(span[1] < a or span[0] > b for a, b in busy.get(mid, [])):
            busy.setdefault(mid, []).append(span)
            failures.append({"machine_id": mid, "day": day, "lead": lead, "down": down, "kind": kind})
            break
failures.sort(key=lambda f: f["day"])

def failure_at(mid, d):
    """The failure this day is in the build-up to, or None."""
    for f in failures:
        if f["machine_id"] == mid and f["day"] - f["lead"] <= d < f["day"]:
            return f
    return None

def is_down(mid, d):
    return any(f["machine_id"] == mid and f["day"] <= d < f["day"] + f["down"] for f in failures)

# ---------------------------------------------------------------- sensors
sensor_rows = []
base = {}
for m in machines:
    pump = m["type"] == "Centrifugal pump"
    base[m["machine_id"]] = (rng.uniform(2.0, 3.4) if pump else rng.uniform(3.0, 4.4),
                             rng.uniform(58, 70) if pump else rng.uniform(72, 84))
for m in machines:
    mid = m["machine_id"]
    bv, bt = base[mid]
    for d, day in enumerate(dates):
        if is_down(mid, d):
            continue
        if rng.random() < 0.03:          # sensor gaps
            continue
        v = bv + rng.gauss(0, 0.18)
        t = bt + rng.gauss(0, 1.2)
        f = failure_at(mid, d)
        if f:
            x = 1 - (f["day"] - d) / f["lead"]      # 0 -> 1 as failure nears
            if f["kind"] == "sensor_vib":
                v += bv * 1.3 * x
            elif f["kind"] == "sensor_temp":
                t += 22 * x
                v += bv * 0.15 * x
            elif f["kind"] == "notes_only":
                v += 0                              # sensor under-reads: the build-up never shows
        if rng.random() < 0.006:                   # one-day spikes that mean nothing
            v += bv * rng.uniform(0.8, 1.4)
        if old_riverbend_pump(m):
            v *= 0.62                              # the miscalibrated sensors
        sensor_rows.append({"date": day.isoformat(), "machine_id": mid,
                            "vibration_mm_s": round(v, 2), "temperature_c": round(t, 1)})

# ---------------------------------------------------------------- notes
def written_id(mid):
    kind, n = mid.split("-")
    n_int = int(n)
    word = "PUMP" if kind == "P" else "COMP"
    return rng.choice([mid, mid, mid, f"{kind}{n_int}", f"{word} {n_int}", f"{kind.lower()}-{n}", f"{word.title()}-{n_int}"])

ROUTINE = ["checked, all ok", "greased brgs", "no leak, temp ok", "routine round, nothing to report",
           "vib ok, temp ok", "no vibration, running smooth", "seal checked ok", "topped up oil",
           "cleaned strainer", "pressure normal", "vib normal", "noise normal, no vib"]
VIB_BAD = ["vib high again", "vibrating, brg noisy", "vib hi, keep an eye", "shaking more than usual",
           "vibration up, logged", "brg noise + vib", "vib high, told shift lead"]
TEMP_BAD = ["temp running hi", "hot to touch, temp up", "temp alarm briefly", "temp high, fan ok?"]
AFTER = ["repaired, bearing replaced", "back in service after seal change", "restarted after repair",
         "new brg fitted, running"]

notes = []
def add_note(mid, d, text):
    m = by_id[mid]
    hh = rng.choice([6, 7, 9, 11, 14, 15, 18, 22])
    notes.append({"logged_at": f"{dates[d].isoformat()} {hh:02d}:{rng.randint(0, 59):02d}",
                  "site": m["site"], "technician": rng.choice(TECHS[m["site_code"]]),
                  "equipment": written_id(mid), "note": text})

for m in machines:
    mid = m["machine_id"]
    d = rng.randint(0, 6)
    while d < DAYS:
        if not is_down(mid, d):
            add_note(mid, d, rng.choice(ROUTINE))
        d += rng.randint(7, 13)

for f in failures:
    mid = f["machine_id"]
    if f["kind"] == "notes_only":
        # two or three vibration notes in the 7 days before the failure
        for d in rng.sample(range(f["day"] - 7, f["day"]), rng.choice([2, 2, 3])):
            add_note(mid, d, rng.choice(VIB_BAD))
    elif f["kind"] == "sensor_vib" and rng.random() < 0.5:
        add_note(mid, f["day"] - rng.randint(1, 5), rng.choice(VIB_BAD))
    elif f["kind"] == "sensor_temp" and rng.random() < 0.6:
        add_note(mid, f["day"] - rng.randint(1, 5), rng.choice(TEMP_BAD))
    add_note(mid, f["day"] + f["down"], rng.choice(AFTER))

# decoys: a single vibration complaint that leads nowhere
for _ in range(14):
    mid = rng.choice([m["machine_id"] for m in machines])
    d = rng.randint(0, DAYS - 1)
    if not is_down(mid, d) and not failure_at(mid, d):
        add_note(mid, d, rng.choice(VIB_BAD))

notes.sort(key=lambda n: n["logged_at"])

# ---------------------------------------------------------------- failure log
CAUSE = {"sensor_vib": ["Bearing failure", "Impeller damage", "Misalignment"],
         "sensor_temp": ["Overheating, valve damage", "Cooling failure"],
         "notes_only": ["Bearing failure", "Bearing failure", "Shaft seal failure"]}
COST_PER_DAY = {"NF": 1_400_000, "RB": 900_000, "CT": 1_800_000}
log = []
for n, f in enumerate(failures, 1):
    m = by_id[f["machine_id"]]
    log.append({"failure_id": f"F-{n:03d}", "machine_id": f["machine_id"], "site": m["site"],
                "failed_on": dates[f["day"]].isoformat(), "downtime_days": f["down"],
                "cause": rng.choice(CAUSE[f["kind"]]),
                "lost_production_inr": f["down"] * COST_PER_DAY[m["site_code"]]})

# ---------------------------------------------------------------- write
def write(path, rows):
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

write(os.path.join(OUT, "equipment.csv"),
      [{k: v for k, v in m.items() if k != "site_code"} for m in machines])
write(os.path.join(OUT, "sensor_readings.csv"), sensor_rows)
write(os.path.join(OUT, "maintenance_notes.csv"), notes)
write(os.path.join(OUT, "failure_log.csv"), log)
write(SOLUTION, [{"failure_id": l["failure_id"], "machine_id": l["machine_id"], "failed_on": l["failed_on"],
                  "kind": f["kind"], "warning_days": f["lead"]} for l, f in zip(log, failures)])

print(f"machines {len(machines)}  sensor rows {len(sensor_rows)}  notes {len(notes)}  failures {len(log)}")
print("kinds:", {k: sum(f['kind'] == k for f in failures) for k in ('sensor_vib', 'sensor_temp', 'notes_only')})
print("lost production INR:", sum(l["lost_production_inr"] for l in log))
