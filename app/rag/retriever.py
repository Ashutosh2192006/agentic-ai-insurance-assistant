import re

from app.rag.indexer import build_policy_index


STOPWORDS = {
    "what", "is", "the", "a", "an", "of", "in",
    "to", "for", "and", "are", "does", "how",
    "can", "i", "my", "this", "that", "under"
}


def tokenize(text: str) -> set[str]:
    """Convert text into searchable keywords."""

    words = re.findall(r"[a-zA-Z0-9]+", text.lower())

    return {
        word for word in words
        if word not in STOPWORDS
    }


def retrieve_policy_chunks(
    query: str,
    top_k: int = 3
) -> list[dict]:
    """Retrieve policy chunks using keyword overlap."""

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero")

    query_words = tokenize(query)

    if not query_words:
        return []

    indexed_chunks = build_policy_index()
    results = []

    for chunk in indexed_chunks:
        chunk_words = tokenize(chunk["content"])
        matched_words = query_words.intersection(chunk_words)

        if matched_words:
            result = chunk.copy()
            result["score"] = len(matched_words)
            results.append(result)

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]
