from pgvector import Vector

from app.core.database import get_connection


def search_chunks(query_embedding: list[float], top_k: int = 3):
    query = """
        SELECT
            content,
            filename,
            1 - (embedding <=> %s) AS score
        FROM document_chunks
        ORDER BY embedding <=> %s
        LIMIT %s
    """

    query_vector = Vector(query_embedding)

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                query,
                (query_vector, query_vector, top_k)
            )
            rows = cursor.fetchall()

    return [
        {
            "document": row[0],
            "filename": row[1],
            "score": float(row[2])
        }
        for row in rows
    ]