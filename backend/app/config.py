import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(override=True)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DOCUMENTS_DIR = DATA_DIR / "documents"
DB_PATH = DATA_DIR / "mediassist.db"

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sample_key")


OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
RERANKER_MODEL = os.getenv("RERANKER_MODEL", "cross-encoder/ms-marco-MiniLM-L-6-v2")
QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", "6333"))
COLLECTION_NAME = os.getenv("QDRANT_COLLECTION", "medibot_chunks")

ROLE_ACCESS_MAP = {
    "doctor": ["general", "clinical", "nursing"],
    "nurse": ["general", "nursing"],
    "billing_executive": ["general", "billing"],
    "technician": ["general", "equipment"],
    "admin": ["general", "clinical", "nursing", "billing", "equipment"],
}

USERS = {
    "dr.mehta": {"password": "doctor123", "role": "doctor", "name": "Dr. Mehta"},
    "nurse.priya": {"password": "nurse123", "role": "nurse", "name": "Nurse Priya"},
    "billing.ravi": {"password": "billing123", "role": "billing_executive", "name": "Ravi Kumar"},
    "tech.anand": {"password": "tech123", "role": "technician", "name": "Anand Singh"},
    "admin.sys": {"password": "admin123", "role": "admin", "name": "System Admin"},
}
