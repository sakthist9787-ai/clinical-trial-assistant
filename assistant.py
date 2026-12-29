from check_window import check_window
from search_meaning import search_meaning

CONFIDENT = 0.35   # at or above: show the answer
UNSURE = 0.20      # between the two: show it, but ask a person to check

def answer(question):
    # Visit date questions are calculated, not searched
    window = check_window(question)
    if window:
        return "CALCULATED", window, None

    section, score = search_meaning(question)
    if section is None or score < UNSURE:
        return "NOT FOUND", None, score
    if score < CONFIDENT:
        return "PLEASE CHECK", section, score
    return "FOUND", section, score

if __name__ == "__main__":
    status, result, score = answer(input("Ask a question: "))
    print("Status:", status)
    if result:
        print(result["text"])
        if "rule" in result:
            print("Rule:", result["rule"])
        print("Source:", result["source"], "-", result["heading"])