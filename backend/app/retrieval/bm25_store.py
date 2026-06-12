import json
from typing import List, Dict, Optional
from pathlib import Path
from rank_bm25 import BM25Okapi
import numpy as np

BM25_DATA_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "bm25_index.json"


class BM25Store:
    def __init__(self):
        self.corpus: List[Dict] = []
        self.tokenized_corpus: List[List[str]] = []
        self.bm25: Optional[BM25Okapi] = None
        self._load()

    def _tokenize(self, text: str) -> List[str]:
        import re
        text = text.lower()
        tokens = re.findall(r'\b\w+\b', text)
        return tokens

    def _load(self):
        if BM25_DATA_PATH.exists():
            data = json.loads(BM25_DATA_PATH.read_text(encoding="utf-8"))
            self.corpus = data.get("corpus", [])
            self.tokenized_corpus = data.get("tokenized", [])
            if self.tokenized_corpus:
                self.bm25 = BM25Okapi(self.tokenized_corpus)

    def _save(self):
        BM25_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "corpus": self.corpus,
            "tokenized": self.tokenized_corpus,
        }
        BM25_DATA_PATH.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def index_chunks(self, chunks: List[Dict]):
        for chunk in chunks:
            tokens = self._tokenize(chunk["text"])
            self.corpus.append(chunk)
            self.tokenized_corpus.append(tokens)

        if self.tokenized_corpus:
            self.bm25 = BM25Okapi(self.tokenized_corpus)
        self._save()

    def search(self, query: str, access_roles: List[str], top_k: int = 10) -> List[Dict]:
        if not self.bm25 or not self.corpus:
            return []

        query_tokens = self._tokenize(query)
        scores = self.bm25.get_scores(query_tokens)

        scored_indices = list(zip(range(len(scores)), scores))
        scored_indices.sort(key=lambda x: x[1], reverse=True)

        results = []
        for idx, score in scored_indices:
            if len(results) >= top_k:
                break
            chunk = self.corpus[idx]
            if chunk.get("collection", "") in access_roles or "admin" in access_roles:
                results.append({
                    "text": chunk["text"],
                    "source_document": chunk["source_document"],
                    "collection": chunk["collection"],
                    "section_title": chunk.get("section_title", ""),
                    "chunk_type": chunk.get("chunk_type", "text"),
                    "score": float(score),
                })

        return results

    def clear(self):
        self.corpus = []
        self.tokenized_corpus = []
        self.bm25 = None
        if BM25_DATA_PATH.exists():
            BM25_DATA_PATH.unlink()
