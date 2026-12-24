from pgvector import Vector

from app.core.database import get_connection


def search_chunks(query_embedding: list[float], top_k: int = 3):
    query = """
    SELECT *
    FROM (
        SELECT
            content,
            filename,
            1 - (embedding <=> %s::vector) AS score,
            page_number
        FROM document_chunks
    ) AS results
    WHERE score > %s
    ORDER BY score DESC
    LIMIT %s
"""

    query_vector = Vector(query_embedding)

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                query,
                (query_vector,0.6, top_k)
            )
            rows = cursor.fetchall()

    return [
        {
            "document": row[0],
            "filename": row[1],
            "score": float(row[2]),
            "page_number":row[3]
        }
        for row in rows
    ]