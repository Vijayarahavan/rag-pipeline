
from qdrant_client.models import (Distance,VectorParams,SparseVectorParams)

from rag.vectorstore.qdrant_client import (client)


def create_collection(collection_name_ingestion):

    # Check whether collection already exists
    if client.collection_exists(collection_name_ingestion):
        print(f"Collection '{collection_name_ingestion}' already exists.")
        return

    # Create collection
    client.create_collection(
        collection_name=collection_name_ingestion,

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

    print(f"Collection '{collection_name_ingestion}' created successfully.")

