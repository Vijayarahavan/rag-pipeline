
from fastapi import FastAPI
from database.connection import Base, engine
from database.models.document import Document
from api.routes.document_routes import router as document_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="RAG Chatbot API")

app.include_router(document_router)


@app.get("/")
def home():
    return {"message": "RAG Chatbot API is running"}
