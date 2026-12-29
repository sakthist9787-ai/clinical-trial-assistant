import csv
from pathlib import Path
from ask import search

path = Path(__file__).parent / "test_questions.csv"
with open(path, encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

passed = 0
for row in rows:
    result = search(row["question"])
    source = result["source"] if result else "none"
    ok = source == row["expected_source"]
    passed += ok

    print(f"\n{row['id']}. {'PASS' if ok else 'FAIL'} - {row['question']}")
    print("   Expected:", row["expected_answer"])
    print("   Got:", result["text"] if result else "Not found")

print(f"\nCorrect source: {passed} of {len(rows)}")