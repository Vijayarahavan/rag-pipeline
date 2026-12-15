from pathlib import Path
from FlagEmbedding import BGEM3FlagModel

from qdrant_client.models import (
    SparseVector,
    Prefetch,
    FusionQuery,
    Fusion
)

from app.vectorstore.qdrant_client import (client,COLLECTION_NAME_RETRIEVAL)


BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "bge-m3"

# Load BGE-M3 model
model = BGEM3FlagModel(
    str(MODEL_PATH),
    use_fp16=False
)

def hybrid_search(question, top_k=5):

    # Generate query embeddings
    output = model.encode(
        [question],
        return_dense=True,
        return_sparse=True,
        return_colbert_vecs=False
    )

    dense_embedding = output["dense_vecs"][0]

    sparse_embedding = output["lexical_weights"][0]

    # Convert sparse embedding to Qdrant format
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

    # Perform hybrid search with RRF
    results = client.query_points(
        collection_name=COLLECTION_NAME_RETRIEVAL,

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

    # Extract retrieved text chunks
    retrieved_chunks = []

    for point in results.points:

        retrieved_chunks.append({
            "text": point.payload["text"],
            "source": point.payload["source"],
            "content_type": point.payload["content_type"],
            "chunk_index": point.payload["chunk_index"]
        })

    return retrieved_chunks






