from typing import List, Dict
import tiktoken

MAX_CHUNK_TOKENS = 512
OVERLAP_TOKENS = 50


def count_tokens(text: str, encoding_name: str = "cl100k_base") -> int:
    encoding = tiktoken.get_encoding(encoding_name)
    return len(encoding.encode(text))


def truncate_to_tokens(text: str, max_tokens: int, encoding_name: str = "cl100k_base") -> str:
    encoding = tiktoken.get_encoding(encoding_name)
    tokens = encoding.encode(text)
    if len(tokens) <= max_tokens:
        return text
    return encoding.decode(tokens[:max_tokens])


def hierarchical_chunk(elements: List[Dict], source_document: str, collection: str) -> List[Dict]:
    chunks = []
    current_section = "Untitled"
    section_elements = []

    for elem in elements:
        if elem["chunk_type"] == "heading":
            if section_elements:
                merged = _merge_section(section_elements, current_section)
                for chunk_text in merged:
                    chunks.append(_build_chunk(chunk_text, source_document, collection, current_section, "text"))
                section_elements = []
            current_section = elem["text"]
            section_elements.append(elem)
        else:
            section_elements.append(elem)

    if section_elements:
        merged = _merge_section(section_elements, current_section)
        for chunk_text in merged:
            chunks.append(_build_chunk(chunk_text, source_document, collection, current_section, "text"))

    return chunks


def _merge_section(elements: List[Dict], section_title: str) -> List[str]:
    merged_text = ""
    for elem in elements:
        prefix = f"[{section_title}] " if section_title else ""
        text = prefix + elem["text"]

        if count_tokens(merged_text + "\n" + text) > MAX_CHUNK_TOKENS:
            if merged_text:
                yield merged_text
            merged_text = text
        else:
            merged_text = merged_text + "\n" + text if merged_text else text

    if merged_text:
        yield merged_text


def _build_chunk(text: str, source_document: str, collection: str, section_title: str, chunk_type: str) -> Dict:
    return {
        "text": truncate_to_tokens(text, MAX_CHUNK_TOKENS),
        "source_document": source_document,
        "collection": collection,
        "section_title": section_title,
        "chunk_type": chunk_type,
    }


def ingest_documents(documents_dir: str, collection: str) -> List[Dict]:
    from pathlib import Path
    from .docling_parser import parse_document

    all_chunks = []
    doc_dir = Path(documents_dir) / collection

    if not doc_dir.exists():
        return all_chunks

    for file_path in doc_dir.iterdir():
        if file_path.suffix.lower() in (".pdf", ".md", ".markdown"):
            elements = parse_document(file_path)
            chunks = hierarchical_chunk(elements, file_path.name, collection)
            all_chunks.extend(chunks)

    return all_chunks
