# tests/check_data.py
import csv, json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')

print("="*60)
print("FILES IN DATA FOLDER:")
print("="*60)
for f in os.listdir(DATA):
    size = os.path.getsize(os.path.join(DATA, f))
    print(f"  {f:<50} {size:>10} bytes")

print()

# Try to find reference.csv
csv_path = os.path.join(DATA, 'reference.csv')

if not os.path.exists(csv_path):
    print("❌ reference.csv NOT FOUND in data folder")
    print("   Run: kaggle competitions download ...")
else:
    with open(csv_path) as f:
        rows = list(csv.DictReader(f))

    print("="*60)
    print("REFERENCE.CSV CONTENTS:")
    print("="*60)
    print(f"Total problems : {len(rows)}")
    print(f"Columns        : {list(rows[0].keys())}")
    print()

    for r in rows:
        preview = r['problem'][:50].replace('\n', ' ')
        print(f"ID: {r['id']:<10} Answer: {r['answer']:<8} {preview}...")

    # Save as JSON
    out = os.path.join(BASE, 'tests', 'reference_problems.json')
    problems = [
        {'id': r['id'], 'problem': r['problem'], 'answer': int(r['answer'])}
        for r in rows
    ]
    with open(out, 'w') as f:
        json.dump(problems, f, indent=2)

    print()
    print(f"Saved {len(problems)} problems to tests/reference_problems.json")
    print("="*60)
    print("ALL GOOD — Ready for Phase 0!")
    print("="*60)
