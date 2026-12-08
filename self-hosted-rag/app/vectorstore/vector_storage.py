
from uuid import uuid5, NAMESPACE_DNS

from qdrant_client.models import (PointStruct,SparseVector)

from app.vectorstore.qdrant_client import (client,COLLECTION_NAME)


def store_embeddings(chunks,dense_embeddings,sparse_embeddings,source_file):

    # Check embedding and chunk counts
    if not (len(chunks) == len(dense_embeddings) == len(sparse_embeddings)):
        raise ValueError("Chunks and embedding counts do not match.")

    points = []

    # Process each chunk
    for index, chunk in enumerate(chunks):

        # Get sparse embedding
        sparse_embedding = sparse_embeddings[index]

        # Convert sparse embedding into Qdrant format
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

        # Generate unique point ID
        point_id = str(
            uuid5(
                NAMESPACE_DNS,
                f"{source_file}_{index}"
            )
        )

        # Create Qdrant point
        point = PointStruct(
            id=point_id,

            vector={
                "dense": dense_embeddings[index].tolist(),
                "sparse": sparse_vector
            },

            # Store original text and metadata
            payload={
                "text": chunk,
                "source": source_file,
                "chunk_index": index
            }
        )

        points.append(point)

    # Store points in Qdrant
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(f"Successfully stored {len(points)} chunks in Qdrant.")




# testing the code.
# if __name__ == "__main__":
#     print("Vector storage module is ready.")
