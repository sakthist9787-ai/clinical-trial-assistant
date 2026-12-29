import re
from load_docs import load_sections

MODEL = None

def get_model():
    # Load the model once, the first time it is needed
    global MODEL
    if MODEL is None:
        from sentence_transformers import SentenceTransformer
        MODEL = SentenceTransformer("all-MiniLM-L6-v2")
    return MODEL

def search_meaning(question):
    sections = load_sections()

    # If the question names a study, look only in that study
    study = re.search(r"[A-Z]{3}-\d{3}", question.upper())
    if study:
        code = study.group().replace("-", "")
        sections = [s for s in sections if code in s["source"]]
        question = re.sub(study.group(), "the study", question, flags=re.I)
    if not sections:
        return None, 0.0

    # Turn the question and sections into numbers, then compare meanings
    model = get_model()
    texts = [s["heading"] + ". " + s["text"] for s in sections]
    vectors = model.encode(texts, normalize_embeddings=True)
    query = model.encode(question, normalize_embeddings=True)
    scores = vectors @ query
    best = int(scores.argmax())
    return sections[best], float(scores[best])

if __name__ == "__main__":
    from ask import search

    # New questions that avoid the exact words in the protocols.
    # The second value is the correct section, or None if not covered.
    tests = [
        ("Is someone who does overnight work allowed in DEF-202?", "Who cannot join"),
        ("Could an expectant mother take part in ABC-101?", "Who cannot join"),
        ("Is a 65 year old eligible for GHI-303?", "Who can join"),
        ("Which dates should a DEF-202 participant come to the clinic?", "Visit schedule"),
        ("What happens if someone applies a different lotion in GHI-303?", "Protocol deviations"),
        ("How much money do ABC-101 volunteers get?", None),
        ("Who is the lead doctor for DEF-202?", None),
        ("What is the visit schedule for XYZ-999?", None),
    ]
    keyword_ok = meaning_ok = covered = 0
    for question, expected in tests:
        k = search(question)
        k_head = k["heading"] if k else None
        m, score = search_meaning(question)
        m_head = m["heading"] if m else None
        print("\n" + question)
        print("  Expected:", expected or "Not found")
        print("  Keyword: ", k_head or "Not found")
        print("  Meaning: ", m_head or "Not found", f"(score {score:.2f})")
        if expected:
            covered += 1
            keyword_ok += k_head == expected
            meaning_ok += m_head == expected
    print(f"\nCovered questions - keyword: {keyword_ok} of {covered}, meaning: {meaning_ok} of {covered}")
