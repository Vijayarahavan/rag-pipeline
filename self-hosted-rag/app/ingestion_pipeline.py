from app.ingestion.docling_loader import load_document
from app.ingestion.label_classifier import classify_document_elements
from app.ingestion.document_processor import process_document
from app.vectorstore.collection_manager import create_collection
from app.vectorstore.ingestion_storage import store_document_embeddings
from dotenv import load_dotenv
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BASE_DIR / ".env")

# Input PDF file
source_file = BASE_DIR / "data" / "documents" / os.getenv("PDF_FILE")

def main(source_file):

    # Step 1: Create Qdrant collection
    create_collection()

    # Step 2: Load document
    doc = load_document(source_file)

    # Step 3: Classify elements
    grouped_elements = classify_document_elements(doc)
    
    print("Image Extraction Debugging")
    print("Total image elements:", len(grouped_elements["images"]))

    for item in grouped_elements["images"]:
        image_data = item.get_image(doc)
        print(item.self_ref, image_data is not None)
        
    # Step 4: Extract, process, chunk and generate embeddings
    extracted_data = process_document(doc, grouped_elements)

    # Step 5: Store all embeddings in Qdrant
    store_document_embeddings(extracted_data, source_file)
 
    print("Ingestion pipeline completed")
if __name__ == "__main__":
    main(source_file)


















