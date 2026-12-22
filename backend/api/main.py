from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.connection import Base, engine
from api.routes.document_routes import router as document_router
from api.routes.chat_routes import router as chat_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="RAG Chatbot API")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(document_router)
app.include_router(chat_router)

@app.get("/")
def home():
    return {"message": "RAG Chatbot API is running"}