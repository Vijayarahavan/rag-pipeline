import re
import os
import shutil
from pathlib import Path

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

router = APIRouter(prefix="/documents",tags=["Documents"])

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

UPLOAD_DIR = BASE_DIR / "data" / "documents"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload",status_code=status.HTTP_201_CREATED)
async def upload_document(file: UploadFile = File(...),db: Session = Depends(get_db)):

    allowed_extensions = {".pdf", ".doc", ".docx", ".txt"}

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(status_code=400,detail="Only PDF, DOC, DOCX and TXT files are allowed")

    # Check whether this filename already exists
    existing_document = db.query(Document).filter(
        Document.filename == file.filename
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
        file_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        if existing_document:
            # Update the existing database record
            existing_document.file_path = file_path
            existing_document.updated_at = current_time

        else:
            # Create a new database record
            new_document = Document(
                filename=file.filename,
                file_path=file_path
            )
            db.add(new_document)

        db.commit()
        # Generate collection name from uploaded filename
        collection_name = Path(file.filename).stem.lower()
        collection_name = re.sub(r"[^a-z0-9_]+", "_", collection_name)
        collection_name = collection_name.strip("_")

        # Delete existing points if the same document is uploaded again
        if existing_document:
            print("Deleting old points...")

            client.delete(
                collection_name=collection_name,
                points_selector=Filter(must=[]),wait=True
            )

            print("Old points deleted successfully")
            print("Points after deletion:", client.get_collection(collection_name).points_count)
        print("4. Ingestion started")
        # Run RAG ingestion pipeline
        run_ingestion(file_path, collection_name)
        print("5. Ingestion completed")

        return {"message": "Document uploaded and ingestion completed successfully"}

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        await file.close()



@router.get("/get", response_model=List[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):

    documents = db.query(Document).order_by(desc(Document.updated_at)).all()

    return documents

BASE_DIR = Path(__file__).resolve().parents[2]

@router.delete("/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == document_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    # Delete file from local folder
    file_path = UPLOAD_DIR / document.filename

    if file_path.exists():
        file_path.unlink()

    # Delete record from database
    db.delete(document)
    db.commit()

    return {"message": "Document deleted successfully"}