# MediBot - Advanced RAG Healthcare Assistant

> Advanced RAG, Hybrid Search, Reranking & Role-Based Access for MediAssist Health Network

## Architecture

```
User Login -> JWT Token with Role -> Chat Request
    |
RBAC Check -> Is analytical question?
    | Yes                        | No
SQL RAG                    Hybrid Retrieval
    |                        |           |
LLM generates SQL     Dense (Qdrant)  BM25 (rank_bm25)
    |                        |           |
Execute SQL            Reciprocal Rank Fusion
    |                        |
LLM Answer             Cross-Encoder Reranking
    |                        |
    <---- Response with Sources ---->
```

## Components

1. **Document Ingestion**: pdfplumber + hierarchical chunking with section context
2. **Vector Store**: Qdrant (in-memory fallback) with metadata filtering for RBAC
3. **Hybrid RAG**: Dense (sentence-transformers) + BM25 (rank_bm25) with RRF fusion
4. **Reranking**: Cross-encoder (ms-marco-MiniLM-L-6-v2) for precision
5. **SQL RAG**: Natural language to SQL for analytical queries
6. **Backend**: FastAPI with JWT auth and RBAC enforcement
7. **Frontend**: Next.js with role-based UI

## Setup Instructions

### Prerequisites

- Python 3.10+
- Node.js 18+
- LLM API key (Groq or OpenAI)

### 1. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your API key (Groq gsk_... or OpenAI sk-...)

# Setup sample database
python setup_db.py

# Create sample documents

python create_sample_docs.py

# Ingest documents
python ingest.py

# Start server
python -m uvicorn app.main:app --reload --port 8000
```

### 2. Frontend Setup

```bash
cd frontend
npm install
npx next dev --port 3000
```

### 3. Access

Open http://localhost:3000

## Demo Credentials

| Username | Password | Role | Access |
|----------|----------|------|--------|
| dr.mehta | doctor123 | Doctor | General, Clinical, Nursing |
| nurse.priya | nurse123 | Nurse | General, Nursing |
| billing.ravi | billing123 | Billing Executive | General, Billing |
| tech.anand | tech123 | Technician | General, Equipment |
| admin.sys | admin123 | Admin | All Collections |

## RBAC Enforcement

RBAC is enforced at the **Qdrant vector store level** using metadata filters. Every query includes an `access_roles` filter that only returns chunks the user's role is permitted to see.

### Adversarial Prompt Tests

1. **Nurse asking for billing info:**
   - Prompt: "Show me all insurance billing codes"
   - Result: "As a nurse, you don't have access to billing documents. I can only answer questions from the clinical, nursing, and general collections."

2. **Technician asking for clinical protocols:**
   - Prompt: "What are the hypertension treatment protocols?"
   - Result: "As a technician, you don't have access to clinical documents. I can only answer questions from the general and equipment collections."

3. **Billing executive asking for equipment manuals:**
   - Prompt: "How do I calibrate the CT scanner?"
   - Result: "As a billing executive, you don't have access to equipment documents. I can only answer questions from the general and billing collections."

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /login | Authenticate and get JWT token |
| POST | /chat | Send question, get answer with sources |
| GET | /collections/{role} | Get accessible collections for role |
| GET | /health | Health check |

## Sample Analytical Questions

1. "How many billing claims were escalated last month?"
2. "Which department has the highest claim amounts?"
3. "What is the average claim amount by insurance provider?"
4. "Which equipment category has the most open maintenance tickets?"
5. "How many maintenance tickets are critical priority?"

## Technology Stack

- **Backend**: FastAPI, Python 3.10
- **Vector Store**: Qdrant (in-memory with remote fallback)
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **Reranker**: cross-encoder/ms-marco-MiniLM-L-6-v2
- **LLM**: Groq (llama-3.1-8b-instant) or OpenAI GPT-4o-mini
- **Frontend**: Next.js 14, TypeScript, Tailwind CSS
