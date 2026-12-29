import csv
from pathlib import Path
from assistant import answer

path = Path(__file__).parent / "test_questions.csv"
with open(path, encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

for row in rows:
    status, result, score = answer(row["question"])
    shown = f"{score:.2f}" if score is not None else "-"
    print(f"\n{row['id']}. {row['question']}")
    print("   Expected:", row["expected_answer"])
    print("   Got:", status, "| score", shown, "|", result["heading"] if result else "-")