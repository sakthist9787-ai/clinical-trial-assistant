from pathlib import Path

def load_sections(folder="docs"):
    sections = []
    for file in sorted(Path(__file__).parent.glob("protocol_*.md")):
        text = file.read_text(encoding="utf-8")
        # Each "## " heading starts a new section
        for part in text.split("\n## ")[1:]:
            heading, body = part.split("\n", 1)
            sections.append({
                "source": file.name,
                "heading": heading.strip(),
                "text": body.strip(),
            })
    return sections

if __name__ == "__main__":
    sections = load_sections()
    print("Sections found:", len(sections))
    print(sections[0])