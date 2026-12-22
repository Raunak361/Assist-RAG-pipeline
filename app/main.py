from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pypdf.errors import PdfReadError

from app.services.gemini_service import generate_response
from app.services.embedding_service import generate_embedding
from app.services.retrieval_service import search_chunks
from app.services.generation_service import generate_answer
from app.services.pdf_service import extract_text
from app.services.chunking_service import split_text
from app.services.storage_service import store_chunk


app = FastAPI(
    title="Assist",
    description="AI-powered Retrieval-Augmented Generation system",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"message": "Assist API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat")
def chat(request: ChatRequest):
    answer = generate_response(request.message)

    return {
        "question": request.message,
        "answer": answer
    }

@app.post("/embed")
def embed(request: ChatRequest):
    vector = generate_embedding(request.message)

    return {
        "text": request.message,
        "dimensions": len(vector),
        "embedding": vector[:5]
    }

@app.post("/search")
def search(request: ChatRequest):

    query_embedding = generate_embedding(request.message)

    results = search_chunks(
        query_embedding=query_embedding,
        top_k=3
    )

    return {"results": results}

@app.post("/ask")
def ask(request: ChatRequest):

    query_embedding = generate_embedding(request.message)

    results = search_chunks(
        query_embedding=query_embedding,
        top_k=3
    )

    if not results:
        raise HTTPException(
            status_code=400,
            detail="Upload a PDF first"
        )

    documents = [
        result["document"]
        for result in results
    ]

    answer = generate_answer(
        question=request.message,
        documents=documents
    )

    return {
        "question": request.message,
        "answer": answer,
        "sources": results
    }
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    try:
        pdf_bytes = await file.read()
        text = extract_text(pdf_bytes)

    except PdfReadError:
        raise HTTPException(
            status_code=400,
            detail="Invalid or unreadable PDF"
        )

    finally:
        await file.close()

    chunks = split_text(text)

    for chunk in chunks:

        embedding = generate_embedding(chunk)

        store_chunk(
            text=chunk,
            embedding=embedding,
            filename=file.filename
        )

    return {
        "filename": file.filename,
        "total_characters": len(text),
        "total_chunks": len(chunks),
        "message": "PDF processed and embeddings stored"
    }