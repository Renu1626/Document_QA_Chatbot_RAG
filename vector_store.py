import re
from collections import Counter


def create_vector_store(chunks):
    return chunks


def search_documents(chunks, question, top_k=3):
    question_words = set(
        re.findall(r"\b\w+\b", question.lower())
    )

    results = []

    for chunk in chunks:
        text = chunk["text"]
        words = re.findall(r"\b\w+\b", text.lower())

        word_counts = Counter(words)
        score = sum(word_counts[word] for word in question_words)

        if score > 0:
            results.append({
                "page": chunk["page"],
                "text": text,
                "score": score
            })

    results.sort(key=lambda item: item["score"], reverse=True)

    return results[:top_k]