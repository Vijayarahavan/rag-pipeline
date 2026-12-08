from pathlib import Path
import numpy as np
from FlagEmbedding import BGEM3FlagModel

# Load BGE-M3 model
model = BGEM3FlagModel(
    r"C:\Users\Admin\Documents\vw_projects\AI_ML\RAG\rag_dev\self-hosted-rag\models\bge-m3",
    use_fp16=False
)
def generate_embeddings(chunks):

    # Generate embeddings
    output = model.encode(
        chunks,
        batch_size=4,
        max_length=8192,
        return_dense=True,
        return_sparse=True,
        return_colbert_vecs=False
    )

    # Extract dense and sparse embeddings
    dense_embeddings = output["dense_vecs"]
    sparse_embeddings = output["lexical_weights"]

    
    return dense_embeddings, sparse_embeddings
    






















# testing code:
# from pathlib import Path
# import numpy as np
# from FlagEmbedding import BGEM3FlagModel
# from app.vectorstore.vector_storage import store_embeddings
# # Define embeddings folder
# embeddings_folder = Path(
#     r"C:\Users\Admin\Documents\vw_projects\AI_ML\RAG\rag_dev\self-hosted-rag\data\processed\embeddings"
# )

# # Create embeddings folder
# embeddings_folder.mkdir(parents=True, exist_ok=True)

# # Load BGE-M3 model
# model = BGEM3FlagModel(
#     r"C:\Users\Admin\Documents\vw_projects\AI_ML\RAG\rag_dev\self-hosted-rag\models\bge-m3",
#     use_fp16=False
# )
# def generate_embeddings(chunks, chunks_file):

#     # Generate embeddings
#     output = model.encode(
#         chunks,
#         batch_size=4,
#         max_length=8192,
#         return_dense=True,
#         return_sparse=True,
#         return_colbert_vecs=False
#     )

#     # Extract dense and sparse embeddings
#     dense_embeddings = output["dense_vecs"]
#     sparse_embeddings = output["lexical_weights"]

#     # Store embeddings in Qdrant
#     store_embeddings(
#         chunks=chunks,
#         dense_embeddings=dense_embeddings,
#         sparse_embeddings=sparse_embeddings,
#         source_file=chunks_file.name
#     )
#     # # print(dense_embeddings)
#     # print("--------------------------------------")
#     # # print(sparse_embeddings)
#     # # Step 6: Save dense embeddings
#     # output_file = embeddings_folder / f"{chunks_file.stem}_dense.npy"
  
#     # np.save(output_file, dense_embeddings)

#     # # Display information
#     # print(f"File: {chunks_file.name}")
#     # print(f"Total chunks: {len(chunks)}")
#     # print(f"Dense embedding shape: {dense_embeddings.shape}")
#     # print(f"Saved: {output_file}")

#     # return dense_embeddings, sparse_embeddings

# # Sparse embeddings will be integrated into Qdrant in the next step.