from app.ingestion.docling_loader import load_document
from app.ingestion.label_classifier import classify_document_elements
from app.ingestion.document_processor import process_document


def main():

    # Step 1: Load document
    doc = load_document("data/sample.pdf")

    # Step 2: Classify document elements
    grouped_elements = classify_document_elements(doc)

    # Step 3: Extract all elements
    extracted_data = process_document(doc, grouped_elements)

    # Step 4: Display extracted data
    print(extracted_data)


if __name__ == "__main__":
    main()


















# from docling.document_converter import DocumentConverter
# from pathlib import Path

# BASE_DIR = Path(__file__).resolve().parents[2]
# extracted_doclingdocument_text_folder = (BASE_DIR / "data" / "processed" / "extracted_doclingdocument_text")
# extracted_doclingdocument_text_folder.mkdir(parents=True, exist_ok=True)
# # Initialize converter
# converter = DocumentConverter()

# # Convert PDF
# result = converter.convert( r"C:\Users\Admin\Documents\GitHub\rag-pipeline\self-hosted-rag\data\documents\RAG_PDF_Loader_Test_Document_(20_Pages)-ABC_Technologies_Pvt_Ltd.pdf")

# # Get document
# doc = result.document

# # Extract only text elements
# extracted_text = []

# for item, level in doc.iterate_items():
#     if item.label == "text" and hasattr(item, "text"):
#         extracted_text.append(item.text)
# print(item)
# print(type(item.label))
# print(type(item.label.value))
# print(item.label)
# print(item.label.value)
# # Combine extracted text
# text_content = "\n".join(extracted_text)

# # print(text_content)
# extracted_doclingdocument_text_path=extracted_doclingdocument_text_folder / "docling_extracted.txt"
# # Save text into a file
# with open(extracted_doclingdocument_text_path, "w", encoding="utf-8") as file:
#     file.write(text_content)