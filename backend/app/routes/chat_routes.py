import re
from fastapi import APIRouter, Depends, HTTPException
from ..models import ChatRequest, ChatResponse
from ..auth import get_current_user
from ..config import ROLE_ACCESS_MAP
from ..retrieval.hybrid_retriever import HybridRetriever
from ..rag.rag_chain import rag_chain
from ..rag.sql_rag import sql_rag_chain

router = APIRouter()
_retriever = None


def get_retriever():
    global _retriever
    if _retriever is None:
        _retriever = HybridRetriever()
    return _retriever

ANALYTICAL_KEYWORDS = [
    "how many claims", "how many tickets", "count of claims", "count of tickets",
    "total claim amount", "total claims", "total tickets",
    "average claim", "average amount",
    "which department has the most", "which category has the most",
    "escalated last month", "escalated this month",
    "pending claims", "approved claims", "denied claims",
    "resolved tickets", "open tickets",
    "maintenance tickets by", "claims by department",
    "claims by insurance", "claims by status",
    "maintenance tickets by category",
]

ANALYTICAL_PATTERNS = [
    r"how many (claims|tickets|maintenance)",
    r"what.*(total|average|sum).*(claim|amount|ticket)",
    r"which (department|category|insurance).*(most|highest|lowest)",
    r"show me.*(statistics|summary|breakdown)",
    r"claims.*last month", r"tickets.*last month",
    r"claims.*this month", r"tickets.*this month",
]


def is_analytical_question(question: str) -> bool:
    q_lower = question.lower()
    if any(kw in q_lower for kw in ANALYTICAL_KEYWORDS):
        return True
    for pattern in ANALYTICAL_PATTERNS:
        if re.search(pattern, q_lower):
            return True
    return False


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, user: dict = Depends(get_current_user)):
    try:
        role = user["role"]
        question = request.question

        if is_analytical_question(question):
            if role not in ("billing_executive", "admin"):
                permitted_collections = ROLE_ACCESS_MAP.get(role, [])
                accessible_names = [c for c in ["general", "clinical", "nursing", "billing", "equipment"] if c in permitted_collections]
                return ChatResponse(
                    answer=f"As a {role.replace('_', ' ')}, you don't have access to analytical database queries. I can only answer questions from the {', '.join(accessible_names)} collections.",
                    sources=[],
                    retrieval_type="hybrid_rag",
                    role=role,
                )

            try:
                answer = sql_rag_chain(question)
                return ChatResponse(
                    answer=answer,
                    sources=[],
                    retrieval_type="sql_rag",
                    role=role,
                )
            except Exception as e:
                return ChatResponse(
                    answer=f"I encountered an error while processing your analytical query: {str(e)}. Please try rephrasing your question.",
                    sources=[],
                    retrieval_type="sql_rag",
                    role=role,
                )

        chunks = get_retriever().retrieve(question, role, top_k=10)

        if not chunks:
            return ChatResponse(
                answer="I couldn't find relevant information for your question in the accessible documents. Please try rephrasing your query.",
                sources=[],
                retrieval_type="hybrid_rag",
                role=role,
            )

        result = rag_chain(question, chunks, role)

        return ChatResponse(
            answer=result["answer"],
            sources=result["sources"],
            retrieval_type=result["retrieval_type"],
            role=role,
        )
    except Exception as e:
        import traceback
        traceback.print_exc()
        return ChatResponse(
            answer=f"An error occurred: {str(e)}",
            sources=[],
            retrieval_type="hybrid_rag",
            role=user.get("role", "unknown"),
        )


@router.get("/collections/{role}")
def get_collections(role: str):
    if role not in ROLE_ACCESS_MAP:
        raise HTTPException(status_code=400, detail="Invalid role")

    collections = ROLE_ACCESS_MAP[role]
    all_collections = ["general", "clinical", "nursing", "billing", "equipment"]

    return {
        "role": role,
        "accessible_collections": collections,
        "all_collections": [
            {"name": c, "accessible": c in collections}
            for c in all_collections
        ],
    }
