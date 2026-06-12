from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import auth_router, chat_router

app = FastAPI(
    title="MediBot API",
    description="Advanced RAG Healthcare Assistant with RBAC",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, tags=["Authentication"])
app.include_router(chat_router, tags=["Chat"])


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "MediBot API"}
