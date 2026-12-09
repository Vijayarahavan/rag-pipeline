from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_and_generate_embeddings(cleaned_text, chunks_file):

    # Initialize recursive text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )
    if not isinstance(cleaned_text, str) or not cleaned_text.strip():
        raise ValueError("Cleaned text is empty or invalid.")
    
    # Split text into chunks 
    chunks = text_splitter.split_text(cleaned_text)

    # Save chunks into a text file
    with open(chunks_file, "w", encoding="utf-8") as file:
        for index, chunk in enumerate(chunks, start=1):
            file.write(f"Chunk {index}:\n")
            file.write(chunk)
            file.write("\n\n")

    return chunks

