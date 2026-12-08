from pathlib import Path
from app.ingestion.document_loader import load_document
from app.ingestion.text_cleaner import clean_text

file_path = r"C:\Users\Admin\Documents\vw_projects\AI_ML\RAG\rag_dev\self-hosted-rag\data\documents\file_handling.pdf"
file_path = Path(file_path)
try:
    # Extract text
    extracted_text = load_document(file_path)

    #  Create extracted text output folder
    extracted_folder = Path(r"C:\Users\Admin\Documents\vw_projects\AI_ML\RAG\rag_dev\self-hosted-rag\data\processed\extracted_text")
    extracted_folder.mkdir(parents=True, exist_ok=True)
    #  Define output file
    extracted_file = extracted_folder / f"{file_path.stem}.txt"

    #  Write extracted text using with open()
    with open(extracted_file, "w", encoding="utf-8") as file:
        file.write(extracted_text)

    print(f"Extracted text saved: {extracted_file}")
except ValueError as e:
    print(e)

cleaned_text = clean_text(extracted_text)

#  Create cleaned text output folder
cleaned_folder = Path(r"C:\Users\Admin\Documents\vw_projects\AI_ML\RAG\rag_dev\self-hosted-rag\data\processed\cleaned_text")
cleaned_folder.mkdir(parents=True, exist_ok=True)
# Define output file
cleaned_file = cleaned_folder / f"{file_path.stem}.txt"

# Write cleaned text using with open()
with open(cleaned_file, "w", encoding="utf-8") as file:
    file.write(cleaned_text)

print(f"cleaned text saved: {cleaned_file}")

