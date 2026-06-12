from typing import List, Dict
from .bm25_store import BM25Store


class HybridRetriever:
    def __init__(self):
        self.bm25_store = BM25Store()
        self.vector_store = None
        try:
            from .vector_store import VectorStore
            self.vector_store = VectorStore()
        except Exception:
            pass

    def index_chunks(self, chunks: List[Dict]):
        access_mapped = []
        for chunk in chunks:
            from ..config import ROLE_ACCESS_MAP
            collection = chunk["collection"]
            access_roles = []
            for role, collections in ROLE_ACCESS_MAP.items():
                if collection in collections:
                    access_roles.append(role)
            chunk["access_roles"] = access_roles
            access_mapped.append(chunk)

        self.bm25_store.index_chunks(access_mapped)
        if self.vector_store:
            try:
                self.vector_store.upsert_chunks(access_mapped)
            except Exception:
                pass

    def retrieve(self, query: str, role: str, top_k: int = 10) -> List[Dict]:
        from ..config import ROLE_ACCESS_MAP
        access_roles = ROLE_ACCESS_MAP.get(role, [])

        sparse_results = self.bm25_store.search(query, access_roles, top_k=top_k)

        if self.vector_store:
            try:
                dense_results = self.vector_store.search(query, access_roles, top_k=top_k)
                return self._reciprocal_rank_fusion(dense_results, sparse_results)[:top_k]
            except Exception:
                pass

        return sparse_results[:top_k]

    def _reciprocal_rank_fusion(
        self,
        dense_results: List[Dict],
        sparse_results: List[Dict],
        k: int = 60,
    ) -> List[Dict]:
        scores: Dict[str, float] = {}
        chunks_map: Dict[str, Dict] = {}

        for rank, result in enumerate(dense_results):
            key = self._result_key(result)
            rrf_score = 1.0 / (k + rank + 1)
            scores[key] = scores.get(key, 0) + rrf_score
            chunks_map[key] = result

        for rank, result in enumerate(sparse_results):
            key = self._result_key(result)
            rrf_score = 1.0 / (k + rank + 1)
            scores[key] = scores.get(key, 0) + rrf_score
            if key not in chunks_map:
                chunks_map[key] = result

        sorted_keys = sorted(scores.keys(), key=lambda x: scores[x], reverse=True)
        return [{**chunks_map[key], "rrf_score": scores[key]} for key in sorted_keys]

    def _result_key(self, result: Dict) -> str:
        return f"{result['source_document']}:{result['text'][:100]}"
