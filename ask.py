import re
from load_docs import load_sections

COMMON = {"a", "an", "the", "is", "in", "of", "for", "to", "what", "when",
          "how", "can", "it", "that", "this", "be", "must"}

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - COMMON

def search(question):
    sections = load_sections()

    # If the question names a study, look only in that study
    study = re.search(r"[A-Z]{3}-\d{3}", question.upper())
    if study:
        code = study.group().replace("-", "")
        sections = [s for s in sections if code in s["source"]]
        question = question.upper().replace(study.group(), "")

    # Score each section by how many words it shares with the question
    best, best_score = None, 0
    for s in sections:
        score = len(words(question) & words(s["heading"] + " " + s["text"]))
        if score > best_score:
            best, best_score = s, score
    return best

if __name__ == "__main__":
    from check_window import check_window

    question = input("Ask a question: ")
    window = check_window(question)
    answer = window or search(question)
    if answer:
        print(answer["text"])
        if window:
            print("Rule:", window["rule"])
        print("Source:", answer["source"], "-", answer["heading"])
    else:
        print("Not found")