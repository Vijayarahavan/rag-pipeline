
import re
from pathlib import Path

from fastapi import APIRouter, HTTPException

from api.schemas.chat_schema import ChatRequest
from rag.retrieval.hybrid_retriever import hybrid_search
from rag.llm.local_llm import generate_response

router = APIRouter(prefix="/chat",tags=["Chatbot"])


@router.post("/ask")
def ask_question(request: ChatRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=400,detail="Please enter a question.")

    # Generate collection name from filename
    collection_name = Path(request.filename).stem.lower()

    collection_name = re.sub(r"[^a-z0-9_]+","_",collection_name).strip("_")

    try:
        # Retrieve relevant document chunks
        retrieved_results = hybrid_search(question=question,collection_name_retrieval=collection_name,top_k=5)

        if not retrieved_results:
            return {
                "filename": request.filename,
                "question": question,
                "answer": "No relevant information found in this document.",
                "sources": []
            }

        # Prepare context
        context = "\n\n".join(
            [
                f"Source: {result['source']}\n"
                f"Content Type: {result['content_type']}\n"
                f"Content: {result['text']}"
                for result in retrieved_results
            ]
        )

        #  Generate answer using Local LLM
        answer = generate_response(
            question=question,
            context=context
        )

        # Return response
        return {
            "filename": request.filename,
            "question": question,
            "answer": answer,
            "sources": retrieved_results
        }

    except Exception as e:
        raise HTTPException(status_code=500,detail=str(e))
