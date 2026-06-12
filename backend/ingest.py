import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from app.ingestion.chunker import ingest_documents
from app.retrieval.hybrid_retriever import HybridRetriever
from app.config import DOCUMENTS_DIR, ROLE_ACCESS_MAP


def main():
    print("=" * 60)
    print("MediBot Document Ingestion Pipeline")
    print("=" * 60)

    retriever = HybridRetriever()

    collections = ["general", "clinical", "nursing", "billing", "equipment"]
    total_chunks = 0

    for collection in collections:
        print(f"\nProcessing collection: {collection}")
        chunks = ingest_documents(str(DOCUMENTS_DIR), collection)

        if chunks:
            retriever.index_chunks(chunks)
            print(f"  Indexed {len(chunks)} chunks")
            total_chunks += len(chunks)
        else:
            print(f"  No documents found in {DOCUMENTS_DIR / collection}")

    print(f"\n{'=' * 60}")
    print(f"Ingestion complete. Total chunks indexed: {total_chunks}")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
