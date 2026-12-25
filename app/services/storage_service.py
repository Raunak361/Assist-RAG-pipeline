from pgvector import Vector

from app.core.database import get_connection
from app.services.embedding_service import generate_embedding


def store_chunk(chunks:[dict]):
    query = """
        INSERT INTO document_chunks (content, embedding, filename,page_number,document_id)
        VALUES (%s, %s, %s,%s,%s)
    """
    for chunk in chunks:
        embedding = Vector(generate_embedding(chunk["chunk"]))

        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    query,
                    (chunk["chunk"], embedding, chunk["filename"],chunk["page_number"],chunk["document_id"])
                )