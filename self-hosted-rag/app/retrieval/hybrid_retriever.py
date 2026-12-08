
from FlagEmbedding import BGEM3FlagModel

from qdrant_client.models import (
    SparseVector,
    Prefetch,
    FusionQuery,
    Fusion
)

from app.vectorstore.qdrant_client import (client,COLLECTION_NAME)

# Step 1: Load BGE-M3 model
model = BGEM3FlagModel(
    r"C:\Users\Admin\Documents\vw_projects\AI_ML\RAG\rag_dev\self-hosted-rag\models\bge-m3",
    use_fp16=False
)


def hybrid_search(question, top_k=5):

    # Step 2: Generate query embeddings
    output = model.encode(
        [question],
        return_dense=True,
        return_sparse=True,
        return_colbert_vecs=False
    )

    dense_embedding = output["dense_vecs"][0]

    sparse_embedding = output["lexical_weights"][0]

    # Step 3: Convert sparse embedding to Qdrant format
    sparse_vector = SparseVector(
        indices=[
            int(token_id)
            for token_id in sparse_embedding.keys()
        ],
        values=[
            float(weight)
            for weight in sparse_embedding.values()
        ]
    )

    # Step 4: Perform hybrid search with RRF
    results = client.query_points(
        collection_name=COLLECTION_NAME,

        prefetch=[
            # Dense vector search
            Prefetch(
                query=dense_embedding.tolist(),
                using="dense",
                limit=top_k
            ),

            # Sparse vector search
            Prefetch(
                query=sparse_vector,
                using="sparse",
                limit=top_k
            )
        ],

        # Combine results using RRF
        query=FusionQuery(
            fusion=Fusion.RRF
        ),

        limit=top_k,
        with_payload=True
    )

    # Step 5: Extract retrieved text chunks
    retrieved_chunks = []

    for point in results.points:

        retrieved_chunks.append({
            "text": point.payload["text"],
            "source": point.payload["source"],
            "chunk_index": point.payload["chunk_index"],
            "score": point.score
        })

    return retrieved_chunks





# for testing porpose:

# # Step 6: Test hybrid retrieval
# if __name__ == "__main__":

#     question = "What is the company leave policy?"

#     results = hybrid_search(question)

#     print("\nUser Question:", question)
#     print("\nRetrieved Results:")

#     for index, result in enumerate(results, start=1):

#         print(f"\nResult {index}")
#         print("Source:", result["source"])
#         print("Chunk:", result["chunk_index"])
#         print("Score:", result["score"])
#         print("Text:", result["text"])
