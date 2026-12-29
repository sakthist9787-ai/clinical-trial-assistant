import re
from load_docs import load_sections

def check_window(question):
    # We need three facts from the question: study, visit and actual day
    study = re.search(r"[A-Z]{3}-\d{3}", question.upper())
    visit = re.search(r"visit (\d+)", question, re.I)
    day = re.search(r"\bday (\d+)", question, re.I)
    if not (study and visit and day):
        return None

    # Find that study's visit schedule
    code = study.group().replace("-", "")
    for s in load_sections():
        if code in s["source"] and s["heading"] == "Visit schedule":
            break
    else:
        return None

    # Read the planned day and the allowed days early or late
    number = visit.group(1)
    planned = re.search(rf"Visit {number} (?:is )?on Day (\d+)", s["text"])
    allowed = re.search(r"up to (\d+) days? early or late", s["text"])
    if not (planned and allowed):
        return None

    # Visit 1 has no early or late allowance in these protocols
    extra = 0 if number == "1" else int(allowed.group(1))
    first = int(planned.group(1)) - extra
    last = int(planned.group(1)) + extra
    actual = int(day.group(1))

    result = "WITHIN the window" if first <= actual <= last else "OUTSIDE the window"
    return {
        "text": f"Day {actual} is {result} (allowed Day {first} to {last}).",
        "rule": s["text"],
        "source": s["source"],
        "heading": s["heading"],
    }

if __name__ == "__main__":
    tests = [
        ("DEF-202 Visit 2 on Day 32", "WITHIN"),
        ("ABC-101 Visit 2 on Day 19", "OUTSIDE"),
        ("ABC-101 Visit 2 on Day 17", "WITHIN"),   # last allowed day
        ("ABC-101 Visit 2 on Day 18", "OUTSIDE"),  # one day too late
        ("GHI-303 Visit 3 on Day 21", "WITHIN"),   # first allowed day
        ("GHI-303 Visit 3 on Day 20", "OUTSIDE"),  # one day too early
    ]
    passed = 0
    for question, expected in tests:
        answer = check_window(question)
        ok = answer is not None and expected in answer["text"]
        passed += ok
        print("PASS" if ok else "FAIL", "-", question, "->", answer["text"] if answer else None)
    print(f"Window checks: {passed} of {len(tests)}")
