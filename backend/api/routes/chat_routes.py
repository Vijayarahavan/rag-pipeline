
import re
import logging
from pathlib import Path

from fastapi import APIRouter, HTTPException

from api.schemas.chat_schema import ChatRequest
from rag.retrieval.hybrid_retriever import hybrid_search
from rag.llm.local_llm import generate_response

# Logger configuration
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat",tags=["Chatbot"])


@router.post("/ask")
def ask_question(request: ChatRequest):

    question = request.question
    filename = request.filename

    logger.info("Chat request received for document: %s", filename)

    if not question:
        logger.warning("Empty question received")
        raise HTTPException(status_code=400,detail="Please enter a question.")

    # Generate collection name from filename
    collection_name = Path(filename).stem.lower()
    collection_name = re.sub(r"[^a-z0-9_]+","_",collection_name).strip("_")

    try:
        # Retrieve relevant document chunks
        logger.info("Retrieving relevant document chunks")

        # Retrieve relevant document chunks
        retrieved_results = hybrid_search(question=question,collection_name_retrieval=collection_name,top_k=5)

        if not retrieved_results:
            logger.warning("No relevant information found in: %s", filename)
            return {
                "filename": filename,
                "question": question,
                "answer": "No relevant information found in this document.",
                "sources": []
            }
        logger.info("Retrieved %s relevant chunks", len(retrieved_results))

    except Exception as e:
        logger.exception("Document retrieval failed")

        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve document information."
        ) from e

    # Prepare context
    try:
        context = "\n\n".join(
            [
                f"Source: {result['source']}\n"
                f"Content Type: {result['content_type']}\n"
                f"Content: {result['text']}"
                for result in retrieved_results
            ]
        )

    except (KeyError, TypeError) as e:
        logger.exception("Failed to prepare retrieved context")

        raise HTTPException(
            status_code=500,
            detail="Failed to prepare document context."
        ) from e
     # Generate answer using Local LLM
    try:
        logger.info("Generating answer using local LLM")

        answer = generate_response(
            question=question,
            context=context
        )

        if not answer or not answer.strip():
            logger.warning("LLM returned an empty answer")

            raise HTTPException(
                status_code=500,
                detail="Unable to generate an answer."
            )

        logger.info("Answer generated successfully")

    except HTTPException:
        raise

    except Exception as e:
        logger.exception("LLM answer generation failed")

        raise HTTPException(
            status_code=500,
            detail="Failed to generate an answer."
        ) from e

    # Return response
    return {
        "filename": filename,
        "question": question,
        "answer": answer,
        "sources": retrieved_results
    }
