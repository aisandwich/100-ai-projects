"""Sanity check, not part of the client pack: does the planted story hold?

Every Monday, rank the machines using only data before that Monday and keep a
top 5. A failure counts as caught if its machine was in the top 5 on the
Monday before it failed (failing within the next 7 days).
  A) sensors only
  B) sensors + naive keyword: any note containing "vib" counts (the trap)
  C) sensors + the field engineer's rule: 2+ real vibration complaints in 7 days
"""
import csv, os, re
from collections import defaultdict
from datetime import date, timedelta

D = os.path.join(os.path.dirname(__file__), "..", "client-pack", "data")
rd = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
sensors, notes, fails = rd("sensor_readings.csv"), rd("maintenance_notes.csv"), rd("failure_log.csv")

def clean_id(s):
    s = s.strip().upper().replace("PUMP", "P").replace("COMP", "C")
    m = re.match(r"([PC])[\s-]*0*(\d+)", s)
    return f"{m.group(1)}-{int(m.group(2)):02d}"

hist = defaultdict(list)
for r in sensors:
    hist[r["machine_id"]].append((date.fromisoformat(r["date"]), float(r["vibration_mm_s"]), float(r["temperature_c"])))

NEG = re.compile(r"\b(vib ok|vib normal|no vib|no vibration)\b")
VIB = re.compile(r"vib|shaking")
note_hits = defaultdict(list)   # id -> [(date, real_complaint, naive_mention)]
for n in notes:
    t = n["note"].lower()
    note_hits[clean_id(n["equipment"])].append(
        (date.fromisoformat(n["logged_at"][:10]), bool(VIB.search(t)) and not NEG.search(t), bool(VIB.search(t))))

def med(xs):
    xs = sorted(xs); return xs[len(xs) // 2] if xs else None

def sensor_score(mid, monday):
    rows = [r for r in hist[mid] if r[0] < monday]
    recent = [r for r in rows if r[0] >= monday - timedelta(5)]
    past = [r for r in rows if monday - timedelta(35) <= r[0] < monday - timedelta(5)]
    if len(recent) < 3 or len(past) < 10:
        return 0
    vr = med([r[1] for r in recent]) / med([r[1] for r in past])
    tr = med([r[2] for r in recent]) - med([r[2] for r in past])
    return max(vr - 1, tr / 20)

def notes_in_week(mid, monday, idx):
    return sum(1 for d, *f in note_hits[mid] if monday - timedelta(7) <= d < monday and f[idx])

ids = sorted(hist)
mondays = [date(2026, 5, 4) + timedelta(7 * w) for w in range(3, 26)]

def run(mode):
    caught, flagged = set(), 0
    for mon in mondays:
        s = {}
        for mid in ids:
            sc = sensor_score(mid, mon)
            if mode == "naive" and notes_in_week(mid, mon, 1) >= 1:
                sc += 1
            if mode == "rule" and notes_in_week(mid, mon, 0) >= 2:
                sc += 1
            s[mid] = sc
        top = set(sorted(ids, key=lambda m: -s[m])[:5])
        for f in fails:
            fd = date.fromisoformat(f["failed_on"])
            if mon <= fd < mon + timedelta(7) and f["machine_id"] in top:
                caught.add(f["failure_id"])
    in_window = [f for f in fails if mondays[0] <= date.fromisoformat(f["failed_on"]) < mondays[-1] + timedelta(7)]
    return len(caught & {f["failure_id"] for f in in_window}), len(in_window)

for mode in ("sensors", "naive", "rule"):
    c, n = run(mode)
    print(f"{mode:8s} caught {c} of {n}")
