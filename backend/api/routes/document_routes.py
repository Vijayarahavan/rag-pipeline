import re
import os
import shutil
from pathlib import Path
import logging

from sqlalchemy import desc
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException,status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

from database.connection import get_db
from database.models.document import Document
from api.schemas.document_schema import DocumentResponse

from qdrant_client.models import Filter
from rag.vectorstore.qdrant_client import client
from rag.ingestion_pipeline import main as run_ingestion

# Logger configuration
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/documents",tags=["Documents"])

BASE_DIR = Path(__file__).resolve().parents[2]  
UPLOAD_DIR = BASE_DIR / "data" / "documents"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload",status_code=status.HTTP_201_CREATED)
async def upload_document(file: UploadFile = File(...),db: Session = Depends(get_db)):
    logger.info("Document upload request received: %s", file.filename)
    #  Sanitize filename
    filename = os.path.basename(file.filename.replace("\\", "/"))

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )
    # Validate file size
    MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB * kb * byte

    if file.size is not None and file.size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 50 MB."
        )
    
    #  Validate file extension
    allowed_extensions = {".pdf", ".doc", ".docx", ".txt"}

    extension = os.path.splitext(filename)[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(status_code=400,detail="Only PDF, DOC, DOCX and TXT files are allowed")

    # Check whether this filename already exists
    existing_document = db.query(Document).filter(
        Document.filename == filename
    ).first()

    current_time = datetime.now()

    # Check the 24-hour restriction
    if existing_document:
        last_updated = existing_document.updated_at
        next_allowed_time = last_updated + timedelta(hours=24)

        if current_time < next_allowed_time:
            remaining = next_allowed_time - current_time
            hours = int(remaining.total_seconds() // 3600)
            minutes = int((remaining.total_seconds() % 3600) // 60)

            raise HTTPException(
                status_code=409,
                detail=f"This document was already uploaded. Please try again after {hours} hours and {minutes} minutes."
            )
    try:
        file_path = os.path.join(UPLOAD_DIR, filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        logger.info("Document saved successfully: %s", filename)
        if existing_document:
            # Update the existing database record
            existing_document.file_path = file_path
            existing_document.updated_at = current_time

        else:
            # Create a new database record
            new_document = Document(filename=filename,file_path=file_path)
            db.add(new_document)

        db.commit()
        logger.info("Document saved in postgresql database: %s", filename)
        # Generate collection name from uploaded filename
        collection_name = Path(filename).stem.lower()
        collection_name = re.sub(r"[^a-z0-9_]+", "_", collection_name)
        collection_name = collection_name.strip("_")

        # Delete existing points if the same document is uploaded again
        if existing_document:
            logger.info("Deleting old points...")

            client.delete(
                collection_name=collection_name,
                points_selector=Filter(must=[]),wait=True
            )

            logger.info("Old points deleted successfully")
            logger.info("Points after deletion: %s", client.get_collection(collection_name).points_count)
        logger.info("Ingestion started")

        # Run RAG ingestion pipeline
        run_ingestion(file_path, collection_name)
        logger.info("Ingestion completed")

        return {"message": "Document uploaded and ingestion completed successfully"}

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()
        logger.exception("Document upload or ingestion failed")

        raise HTTPException(status_code=500,detail="Document upload or ingestion failed.") from e

    finally:
        await file.close()



@router.get("/get", response_model=List[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):
    logger.info("Fetching uploaded documents")
    documents = db.query(Document).order_by(desc(Document.updated_at)).all()

    return documents



@router.delete("/{document_id}")
def delete_document(document_id: int,db: Session = Depends(get_db)):

    logger.info("Delete request received for document ID: %s", document_id)

    document = db.query(Document).filter(Document.id == document_id).first()
    
    if not document:

        logger.warning("Document not found: %s", document_id)

        raise HTTPException(status_code=404,detail="Document not found")

    # Delete file from local folder
    file_path = UPLOAD_DIR / document.filename

    if file_path.exists():
        file_path.unlink()
        logger.info("Physical file deleted: %s", file_path)
    else:
        logger.warning("Physical file not found: %s", file_path)
    # Delete record from database
    db.delete(document)
    db.commit()
    logger.info("Document deleted successfully: %s", document_id)
    return {"message": "Document deleted successfully"}