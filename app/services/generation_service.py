from app.services.gemini_service import client
from app.core.config import settings


def generate_answer(question: str, documents: list[dict]) -> str:

    context = "\n".join(
        document["document"]
        for document in documents
    )

    

    page_number = "from page number " + ", ".join(
    str(i["page_number"]) for i in documents
)
    

    prompt = f"""
You are a question-answering assistant.

Answer the question using only the provided context.

If the context does not contain enough information
to answer the question, say that the information
is not available in the provided documents.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model=settings.generation_model,
        contents=prompt
    )

    return f"{response.text}\nFile name = {documents[0]['filename']}\n{page_number}"