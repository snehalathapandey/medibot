import re
from pathlib import Path
from typing import List, Dict


def parse_pdf(file_path: Path) -> List[Dict]:
    import pdfplumber
    elements = []

    with pdfplumber.open(str(file_path)) as pdf:
        for page_num, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text:
                for line in text.split("\n"):
                    line = line.strip()
                    if not line:
                        continue
                    if line.startswith("#") or (len(line) < 80 and line.isupper()):
                        chunk_type = "heading"
                    else:
                        chunk_type = "text"
                    elements.append({
                        "text": line,
                        "chunk_type": chunk_type,
                        "page": page_num + 1,
                    })

            tables = page.extract_tables()
            for table in tables:
                if table:
                    for row in table:
                        if row:
                            row_text = " | ".join(str(cell) if cell else "" for cell in row)
                            if row_text.strip():
                                elements.append({
                                    "text": row_text,
                                    "chunk_type": "table",
                                    "page": page_num + 1,
                                })

    return elements


def parse_markdown(file_path: Path) -> List[Dict]:
    content = file_path.read_text(encoding="utf-8")
    lines = content.split("\n")
    elements = []
    in_code_block = False
    code_buffer = []
    table_buffer = []

    def flush_table():
        nonlocal table_buffer
        if table_buffer:
            combined = "\n".join(table_buffer)
            elements.append({
                "text": combined,
                "chunk_type": "table",
                "page": 0,
            })
            table_buffer = []

    for line in lines:
        if line.strip().startswith("```"):
            if in_code_block:
                flush_table()
                elements.append({
                    "text": "\n".join(code_buffer),
                    "chunk_type": "code",
                    "page": 0,
                })
                code_buffer = []
                in_code_block = False
            else:
                flush_table()
                in_code_block = True
            continue

        if in_code_block:
            code_buffer.append(line)
            continue

        stripped = line.strip()
        if not stripped:
            flush_table()
            continue

        if stripped.startswith("#"):
            flush_table()
            elements.append({
                "text": stripped.lstrip("#").strip(),
                "chunk_type": "heading",
                "page": 0,
            })
        elif stripped.startswith("|"):
            table_buffer.append(stripped)
        else:
            flush_table()
            elements.append({
                "text": stripped,
                "chunk_type": "text",
                "page": 0,
            })

    flush_table()
    return elements


def parse_document(file_path: Path) -> List[Dict]:
    suffix = file_path.suffix.lower()
    if suffix == ".pdf":
        return parse_pdf(file_path)
    elif suffix in (".md", ".markdown"):
        return parse_markdown(file_path)
    else:
        raise ValueError(f"Unsupported file format: {suffix}")
