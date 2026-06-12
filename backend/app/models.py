from pydantic import BaseModel
from typing import List, Optional


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    token: str
    role: str
    name: str


class ChatRequest(BaseModel):
    question: str


class SourceChunk(BaseModel):
    source_document: str
    section_title: str
    collection: str
    chunk_type: str
    text: str


class ChatResponse(BaseModel):
    answer: str
    sources: List[dict]
    retrieval_type: str
    role: str


class CollectionInfo(BaseModel):
    name: str
    accessible: bool
