from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.routers.user_router import router as user_router
from app.routers.chat_router import router as chat_router
from app.routers.document_router import router as document_router

from app.models.chat import ChatMessage

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Chat Assistance API",
    version="1.0.0"
)

app.include_router(user_router)
app.include_router(chat_router)
app.include_router(document_router)

@app.get("/")
def home():
    return {
        "message": "Chat Assistance Backend Running Successfully 🚀"
    }