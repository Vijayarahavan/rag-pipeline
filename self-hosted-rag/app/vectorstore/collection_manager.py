
from qdrant_client.models import (
    Distance,
    VectorParams,
    SparseVectorParams
)

from app.vectorstore.qdrant_client import (
    client,
    COLLECTION_NAME_INGESTION
)


def create_collection():

    # Check whether collection already exists
    if client.collection_exists(COLLECTION_NAME_INGESTION):
        print(f"Collection '{COLLECTION_NAME_INGESTION}' already exists.")
        return

    # Create collection
    client.create_collection(
        collection_name=COLLECTION_NAME_INGESTION,

        # Dense vector configuration
        vectors_config={
            "dense": VectorParams(
                size=1024,
                distance=Distance.COSINE
            )
        },

        # Sparse vector configuration
        sparse_vectors_config={
            "sparse": SparseVectorParams()
        }
    )

    print(f"Collection '{COLLECTION_NAME_INGESTION}' created successfully.")

