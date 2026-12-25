from uuid import uuid4

from rag.ingestion.docling_loader import load_document
from rag.ingestion.label_classifier import classify_document_elements
from rag.ingestion.document_processor import process_document
from rag.vectorstore.collection_manager import (create_collection)
from rag.vectorstore.ingestion_storage import store_document_embeddings


def main(source_file, collection_name_ingestion):

    #  Generate a unique physical collection name
    target_collection = f"{collection_name_ingestion}_{uuid4().hex}"

    # Create a new Qdrant collection
    create_collection(target_collection)

    # Load document
    doc = load_document(source_file)

    # Classify elements
    grouped_elements = classify_document_elements(doc)
    print("Image Extraction Debugging")
    print("Total image elements:", len(grouped_elements["images"]))

    for item in grouped_elements["images"]:
        image_data = item.get_image(doc)
        print(item.self_ref, image_data is not None)

    # Process document
    extracted_data = process_document(doc, grouped_elements)

    # Store embeddings
    store_document_embeddings(extracted_data,source_file,target_collection)

    print("Ingestion completed successfully")

    return target_collection



















