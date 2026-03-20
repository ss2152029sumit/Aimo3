import csv, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")

print("=" * 60)
print("FILES IN DATA FOLDER:")
print("=" * 60)

if not os.path.exists(DATA):
    print("ERROR: data folder not found at:", DATA)
else:
    for f in os.listdir(DATA):
        size = os.path.getsize(os.path.join(DATA, f))
        print(f"  {f:<50} {size:>10} bytes")

print()

csv_path = os.path.join(DATA, "reference.csv")

if not os.path.exists(csv_path):
    print("reference.csv NOT FOUND")
    print("Run this to download it:")
    print("  kaggle competitions download -c ai-mathematical-olympiad-progress-prize-3 -p data")
else:
    with open(csv_path) as f:
        rows = list(csv.DictReader(f))

    print("=" * 60)
    print("REFERENCE.CSV CONTENTS:")
    print("=" * 60)
    print("Total problems:", len(rows))
    print("Columns:", list(rows[0].keys()))
    print()

    for r in rows:
        preview = r["problem"][:50].replace("\n", " ")
        print("ID:", r["id"], "| Answer:", r["answer"], "|", preview)

    out = os.path.join(BASE, "tests", "reference_problems.json")
    problems = [
        {"id": r["id"], "problem": r["problem"], "answer": int(r["answer"])}
        for r in rows
    ]
    with open(out, "w") as f:
        json.dump(problems, f, indent=2)

    print()
    print("Saved", len(problems), "problems to tests/reference_problems.json")
    print("=" * 60)
    print("ALL GOOD - Ready for Phase 0!")
    print("=" * 60)
