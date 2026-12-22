# 🤖 Assist — AI-Powered Retrieval-Augmented Generation

<p align="center">
  <strong>Chat with your documents. Get intelligent answers backed by context.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/Google-Gemini-4285F4?logo=google" />
  <img src="https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql" />
  <img src="https://img.shields.io/badge/pgvector-Vector%20Search-336791" />
</p>

---

## 📌 Overview

**Assist** is an AI-powered Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask natural-language questions about their contents.

Instead of relying entirely on an LLM's pretrained knowledge, Assist retrieves relevant information from uploaded documents and provides it as context to Google's Gemini model to generate accurate, context-aware responses.

The application combines semantic search, vector embeddings, and LLM-powered generation to make document interaction more intelligent.

## ✨ Features

- 📄 **PDF Upload:** Upload PDF documents through a REST API.
- ✂️ **Text Chunking:** Split extracted document text into smaller overlapping chunks.
- 🧠 **Embedding Generation:** Generate vector embeddings using Google's Gemini embedding model.
- 🗄️ **Persistent Storage:** Store document chunks and embeddings in PostgreSQL using pgvector.
- 🔍 **Semantic Search:** Retrieve relevant document chunks using cosine similarity.
- 🤖 **AI-Powered Answers:** Generate contextual responses using Gemini.
- 📚 **Source Attribution:** Return retrieved document chunks alongside generated answers.
- ⚡ **REST API:** Expose functionality through FastAPI endpoints.

## 🏗️ Architecture

Assist follows a two-stage RAG pipeline.

### 1. Document Ingestion Pipeline

When a user uploads a PDF:

```text
       PDF Upload
           |
           v
    Text Extraction
           |
           v
      Text Chunking
           |
           v
   Gemini Embeddings
           |
           v
   PostgreSQL + pgvector
```

Each document chunk is converted into a numerical vector representation and stored in PostgreSQL alongside its original text and filename.

### 2. Retrieval & Generation Pipeline

When a user asks a question:

```text
       User Question
             |
             v
    Generate Query Embedding
             |
             v
    PostgreSQL Vector Search
             |
             v
     Retrieve Top 3 Chunks
             |
             v
       Gemini LLM
             |
             v
      Contextual Answer
             |
             v
     Answer + Sources
```

The retrieved chunks provide context to the LLM, allowing it to answer questions using the uploaded documents.

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Core programming language |
| FastAPI | REST API framework |
| Google Gemini API | Embeddings and answer generation |
| `gemini-embedding-001` | Text embedding generation |
| `gemini-2.5-flash` | LLM-based answer generation |
| PostgreSQL | Persistent database |
| pgvector | Vector storage and similarity search |
| Psycopg 3 | PostgreSQL database connectivity |
| PyPDF | PDF text extraction |
| Docker | Database containerization |
| Pydantic Settings | Environment configuration |

## 📂 Project Structure

```text
assist/
│
├── app/
│   ├── core/
│   │   ├── config.py
│   │   └── database.py
│   │
│   ├── services/
│   │   ├── gemini_service.py
│   │   ├── embedding_service.py
│   │   ├── chunking_service.py
│   │   ├── pdf_service.py
│   │   ├── storage_service.py
│   │   ├── similarity_service.py
│   │   ├── retrieval_service.py
│   │   └── generation_service.py
│   │
│   └── main.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Getting Started

### Prerequisites

Make sure you have installed:

- Python 3.13+
- Docker Desktop
- Google Gemini API key
- Git

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/assist.git

cd assist
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start PostgreSQL with pgvector

```powershell
docker run -d `
  --name assist-db `
  -e POSTGRES_USER=assist `
  -e POSTGRES_PASSWORD=assist123 `
  -e POSTGRES_DB=assist `
  -p 127.0.0.1:5432:5432 `
  -v assist_pgdata:/var/lib/postgresql/data `
  pgvector/pgvector:pg17
```

### 5. Enable pgvector

Connect to PostgreSQL:

```bash
docker exec -it assist-db psql -U assist -d assist
```

Execute:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

Create the document chunks table:

```sql
CREATE TABLE document_chunks (
    id BIGSERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    filename VARCHAR(255) NOT NULL,
    embedding VECTOR(768) NOT NULL
);
```

Exit PostgreSQL:

```sql
\q
```

### 6. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key

DATABASE_URL=postgresql://assist:assist123@localhost:5432/assist
```

Never commit your API key or `.env` file to GitHub.

### 7. Run the application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## 🔌 API Documentation

### 1. Health Check

**GET** `/health`

Checks whether the API is running.

Example response:

```json
{
  "status": "healthy"
}
```

### 2. Upload PDF

**POST** `/upload`

Uploads a PDF, extracts its text, generates chunks and embeddings, and stores them in PostgreSQL.

Request: `multipart/form-data`

| Parameter | Type | Description |
|---|---|---|
| file | PDF | Document to upload |

Example response:

```json
{
  "filename": "employee_policy.pdf",
  "total_characters": 4500,
  "total_chunks": 12,
  "message": "PDF processed and embeddings stored"
}
```

### 3. Search Documents

**POST** `/search`

Performs semantic search and returns the most relevant document chunks.

Request:

```json
{
  "message": "How many days of annual leave do employees receive?"
}
```

### 4. Ask a Question

**POST** `/ask`

Retrieves relevant document chunks and passes them to Gemini to generate a contextual answer.

Request:

```json
{
  "message": "How many days of annual leave do employees receive?"
}
```

Example response:

```json
{
  "question": "How many days of annual leave do employees receive?",
  "answer": "Employees receive 20 days of annual leave.",
  "sources": [
    {
      "document": "Employees receive 20 days of annual leave.",
      "filename": "employee_policy.pdf",
      "score": 0.92
    }
  ]
}
```

### 5. Generate Embeddings

**POST** `/embed`

Generates an embedding for the provided text.

Request:

```json
{
  "message": "What is Retrieval-Augmented Generation?"
}
```

### 6. General Chat

**POST** `/chat`

Sends a message directly to Gemini without document retrieval.

Request:

```json
{
  "message": "Explain how RAG works."
}
```

## 🔬 How Semantic Search Works

Assist uses vector embeddings to represent text as numerical vectors.

Both document chunks and user questions are converted into embeddings using Gemini.

pgvector then calculates cosine distance to identify the most relevant chunks.

The SQL query used for retrieval:

```sql
SELECT
    content,
    filename,
    1 - (embedding <=> %s) AS score
FROM document_chunks
ORDER BY embedding <=> %s
LIMIT 3;
```

The `<=>` operator calculates cosine distance.

Similarity is calculated as:

```text
Cosine Similarity = 1 - Cosine Distance
```

A lower cosine distance indicates greater semantic similarity.

## 🧠 Understanding RAG

Retrieval-Augmented Generation combines two important operations:

**Retrieval:** Find relevant information from an external knowledge source.

**Generation:** Provide that information to an LLM to generate a natural-language response.

This allows Assist to answer questions based on uploaded documents instead of depending solely on the model's pretrained knowledge.

## 🚀 Future Improvements

- [ ] Document listing and deletion APIs
- [ ] Duplicate document detection
- [ ] Improved chunking strategies
- [ ] Vector indexing using HNSW
- [ ] Metadata filtering
- [ ] Conversation history
- [ ] Streaming responses
- [ ] Multi-document retrieval
- [ ] User authentication and document ownership
- [ ] Frontend chat interface
- [ ] Deployment and production configuration

## 🎯 Learning Outcomes

Building Assist involved working with:

- Retrieval-Augmented Generation architecture
- Large Language Models and embedding models
- Semantic search and cosine similarity
- Vector databases and pgvector
- PostgreSQL integration with Python
- REST API development using FastAPI
- PDF processing and text chunking
- Docker-based database setup

## 👨‍💻 Author

**Raunak Pandey**

B.Tech Computer Science Student | Backend Development | AI Engineering

- GitHub: https://github.com/Raunak361

---

<p align="center">
  <strong>Built with Python, FastAPI, PostgreSQL and Gemini ❤️</strong>
  <br/>
  <sub>Assist — Making documents easier to understand.</sub>
</p>