stored_chunks = []


def store_chunk(
    text: str,
    embedding: list[float],
    filename: str
):
    stored_chunks.append({
        "text": text,
        "embedding": embedding,
        "filename": filename
    })


def get_chunks():
    return stored_chunks