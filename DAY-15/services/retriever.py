from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def retrieve(question):
    path = Path(__file__).resolve().parent.parent / "static" / "knowledge.txt"
    text = path.read_text(encoding="utf-8")

    sections = []
    current_heading = "GENERAL INFORMATION"
    current_content = []

    for line in text.splitlines():
        line = line.strip()

        if not line:
            continue

        if line.endswith(":"):
            if current_content:
                sections.append(current_heading + "\n" + " ".join(current_content))
            current_heading = line.rstrip(":")
            current_content = []
        elif line == "College Student Help Information":
            continue
        else:
            current_content.append(line)

    if current_content:
        sections.append(current_heading + "\n" + " ".join(current_content))

    if not sections:
        return "No knowledge documents found."

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    matrix = vectorizer.fit_transform(sections + [question])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()

    best_index = scores.argmax()

    if scores[best_index] == 0:
        return "The answer is not available in the knowledge file."

    return sections[best_index] + "\nSource: knowledge.txt"
