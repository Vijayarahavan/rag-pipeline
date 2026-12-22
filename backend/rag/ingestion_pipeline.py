from rag.ingestion.docling_loader import load_document
from rag.ingestion.label_classifier import classify_document_elements
from rag.ingestion.document_processor import process_document
from rag.vectorstore.collection_manager import create_collection
from rag.vectorstore.ingestion_storage import store_document_embeddings



def main(source_file,collection_name_ingestion):

    # Step 1: Create Qdrant collection
    create_collection(collection_name_ingestion)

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
    store_document_embeddings(extracted_data, source_file,collection_name_ingestion)
 
    print("Ingestion pipeline completed")



















