from app.services.policy_loader import load_policy_documents
from app.rag.chunker import split_text


def build_policy_index() -> list[dict]:
    """Create searchable chunks with source metadata."""

    documents = load_policy_documents()
    indexed_chunks = []

    for document in documents:
        chunks = split_text(document["content"])

        for index, chunk in enumerate(chunks):
            indexed_chunks.append({
                "chunk_id": f"{document['source']}_{index}",
                "source": document["source"],
                "chunk_index": index,
                "content": chunk
            })

    return indexed_chunks
