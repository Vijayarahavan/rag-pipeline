
from qdrant_client.models import (
    Distance,
    VectorParams,
    SparseVectorParams
)

from app.vectorstore.qdrant_client import (
    client,
    COLLECTION_NAME
)


def create_collection():

    # Check whether collection already exists
    if client.collection_exists(COLLECTION_NAME):
        print(f"Collection '{COLLECTION_NAME}' already exists.")
        return

    # Create collection
    client.create_collection(
        collection_name=COLLECTION_NAME,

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

    print(f"Collection '{COLLECTION_NAME}' created successfully.")


if __name__ == "__main__":
    create_collection()
