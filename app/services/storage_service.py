from pgvector import Vector

from app.core.database import get_connection


def store_chunk(text: str, embedding: list[float], filename: str):
    query = """
        INSERT INTO document_chunks (content, embedding, filename)
        VALUES (%s, %s, %s)
    """

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                query,
                (text, Vector(embedding), filename)
            )