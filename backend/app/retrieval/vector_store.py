from typing import List, Dict, Optional
from pathlib import Path
from qdrant_client import QdrantClient
from qdrant_client.models import (
    VectorParams,
    Distance,
    PointStruct,
    Filter,
    FieldCondition,
    MatchValue,
    MatchAny,
)
from sentence_transformers import SentenceTransformer
from ..config import EMBEDDING_MODEL, QDRANT_HOST, QDRANT_PORT, COLLECTION_NAME, DATA_DIR

QDRANT_PATH = str(DATA_DIR / "qdrant_storage")


class VectorStore:
    def __init__(self):
        try:
            self.client = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)
            self.client.get_collections()
        except Exception:
            Path(QDRANT_PATH).mkdir(parents=True, exist_ok=True)
            self.client = QdrantClient(path=QDRANT_PATH)
        self.encoder = SentenceTransformer(EMBEDDING_MODEL)
        self.collection_name = COLLECTION_NAME
        self._ensure_collection()

    def _ensure_collection(self):
        collections = [c.name for c in self.client.get_collections().collections]
        if self.collection_name not in collections:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=384, distance=Distance.COSINE),
            )

    def upsert_chunks(self, chunks: List[Dict]):
        if not chunks:
            return

        texts = [c["text"] for c in chunks]
        embeddings = self.encoder.encode(texts, show_progress_bar=False).tolist()

        points = []
        for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
            access_roles = chunk.get("access_roles", [])
            points.append(
                PointStruct(
                    id=i + 1000000,
                    vector=embedding,
                    payload={
                        "text": chunk["text"],
                        "source_document": chunk["source_document"],
                        "collection": chunk["collection"],
                        "section_title": chunk.get("section_title", ""),
                        "chunk_type": chunk.get("chunk_type", "text"),
                        "access_roles": access_roles,
                    },
                )
            )

        self.client.upsert(
            collection_name=self.collection_name,
            points=points,
        )

    def search(
        self,
        query: str,
        access_roles: List[str],
        top_k: int = 10,
    ) -> List[Dict]:
        query_vector = self.encoder.encode([query])[0].tolist()

        role_filter = Filter(
            must=[
                FieldCondition(
                    key="access_roles",
                    match=MatchAny(any=access_roles),
                )
            ]
        )

        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            query_filter=role_filter,
            limit=top_k,
        )

        return [
            {
                "text": hit.payload["text"],
                "source_document": hit.payload["source_document"],
                "collection": hit.payload["collection"],
                "section_title": hit.payload.get("section_title", ""),
                "chunk_type": hit.payload.get("chunk_type", "text"),
                "score": hit.score,
            }
            for hit in results
        ]

    def get_collection_count(self) -> int:
        return self.client.get_collection(self.collection_name).points_count or 0
