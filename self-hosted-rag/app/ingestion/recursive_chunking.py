from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_and_generate_embeddings(cleaned_text, chunks_file):

    # Initialize recursive text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )

    # Split text into chunks 
    chunks = text_splitter.split_text(cleaned_text)

    # Save chunks into a text file
    with open(chunks_file, "w", encoding="utf-8") as file:
        for index, chunk in enumerate(chunks, start=1):
            file.write(f"Chunk {index}:\n")
            file.write(chunk)
            file.write("\n\n")

    return chunks






# test code:
# from pathlib import Path
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from app.embeddings.bge_m3_embedding import generate_embeddings

# # Define cleaned text folder
# cleaned_folder = Path(
#     r"C:\Users\Admin\Documents\vw_projects\AI_ML\RAG\rag_dev\self-hosted-rag\data\processed\cleaned_text"
# )

# # Define chunks output folder
# chunks_folder = Path(
#     r"C:\Users\Admin\Documents\vw_projects\AI_ML\RAG\rag_dev\self-hosted-rag\data\processed\chunks"
# )

# # Create chunks folder
# chunks_folder.mkdir(parents=True, exist_ok=True)


# # Initialize recursive text splitter
# text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=500,
#     chunk_overlap=100,
#     separators=["\n\n", "\n", " ", ""]
# )


# # Step 5: Read cleaned text files
# for cleaned_file in cleaned_folder.glob("*.txt"):

#     with open(cleaned_file, "r", encoding="utf-8") as file:
#         cleaned_text = file.read()

#     # Step 6: Split text into chunks (chunks will be list)
#     chunks = text_splitter.split_text(cleaned_text)
    
#     # Step 7: Save chunks
#     chunks_file = chunks_folder / f"{cleaned_file.stem}_chunks.txt"

#     dense_embeddings, sparse_embeddings = generate_embeddings(chunks,chunks_file)
    
#     with open(chunks_file, "w", encoding="utf-8") as file:
#         for index, chunk in enumerate(chunks, start=1):

#             file.write(f"Chunk {index}:\n")
#             file.write(chunk)
#             file.write("\n\n")

#     print(f"File: {cleaned_file.name}")
#     print(f"Total chunks: {len(chunks)}")
#     print(f"Chunks saved: {chunks_file}")
