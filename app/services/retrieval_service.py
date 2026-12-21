from app.services.similarity_service import cosine_similarity


def search_chunks(
    query_embedding: list[float],
    chunks: list[dict],
    top_k: int = 3
) -> list[dict]:

    results = []

    for chunk in chunks:
        score = cosine_similarity(
            query_embedding,
            chunk["embedding"]
        )

        results.append({
            "document": chunk["text"],
            "filename": chunk["filename"],
            "score": score
        })

    results.sort(
        key=lambda result: result["score"],
        reverse=True
    )

    return results[:top_k]