import os
from pathlib import Path
from app.ingestion.document_loader import load_document
from app.ingestion.text_cleaner import clean_text
from app.ingestion.recursive_chunking import chunk_and_generate_embeddings
from app.embeddings.bge_m3_embedding import generate_embeddings
from app.vectorstore.vector_storage import store_embeddings
from app.vectorstore.collection_manager import create_collection
from dotenv import load_dotenv

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BASE_DIR / ".env")

# Input PDF file
file_path = BASE_DIR / "data" / "documents" / os.getenv("PDF_FILE")

# Chunks file
chunks_file = BASE_DIR / "data" / "processed" / "chunks" / os.getenv("CHUNKS_FILE")

def process_document():

    try:
        # Step 1: Extract text from document
        extracted_text = load_document(file_path)

        # Step 2: Save extracted text
        extracted_folder = Path("data/processed/extracted_text")
        extracted_folder.mkdir(parents=True, exist_ok=True)

        #  Define output file
        extracted_file = extracted_folder / f"{file_path.stem}.txt"

        #  Write extracted text using with open()
        with open(extracted_file, "w", encoding="utf-8") as file:
            file.write(extracted_text)

        print(f"Extracted text saved: {extracted_file}")
         # Step 3: Clean extracted text
        cleaned_text = clean_text(extracted_text)

        # Step 4: Save cleaned text
        cleaned_folder = Path("data/processed/cleaned_text")
        cleaned_folder.mkdir(parents=True, exist_ok=True)
    
        # Define output file
        cleaned_file = cleaned_folder / f"{file_path.stem}.txt"

        # Write cleaned text using with open()
        with open(cleaned_file, "w", encoding="utf-8") as file:
            file.write(cleaned_text)

        print(f"cleaned text saved: {cleaned_file}")

        print("Document processing completed successfully!")
        return cleaned_text
    except (ValueError, FileNotFoundError) as e:
        print(f"Document processing failed: {e}")
def main():
    cleaned_text=process_document()
    chunks = chunk_and_generate_embeddings(
        cleaned_text,
        chunks_file
    )
    # Generate dense and sparse embeddings
    dense_embeddings, sparse_embeddings = generate_embeddings(chunks)

    # Create collection
    create_collection()
    
    # Store embeddings in Qdrant
    store_embeddings(
        chunks=chunks,
        dense_embeddings=dense_embeddings,
        sparse_embeddings=sparse_embeddings,
        source_file=file_path.name
    )

if __name__ == "__main__":
    main()