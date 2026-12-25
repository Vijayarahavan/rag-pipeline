
from uuid import uuid5, NAMESPACE_DNS

from qdrant_client.models import PointStruct, SparseVector

from rag.vectorstore.qdrant_client import (client)


def store_embeddings(
    collection_name_ingestion,    
    chunks,
    dense_embeddings,
    sparse_embeddings,
    source_file,
    content_type,
    metadata=None
):

    if not (
        len(chunks) == len(dense_embeddings) == len(sparse_embeddings)
    ):
        raise ValueError("Chunks and embedding counts do not match.")

    points = []

    metadata = metadata or {}

    for index, chunk in enumerate(chunks):

        sparse_embedding = sparse_embeddings[index]

        sparse_vector = SparseVector(
            indices=[int(token_id) for token_id in sparse_embedding.keys()],
            values=[float(weight) for weight in sparse_embedding.values()]
        )

        point_id = str(
            uuid5(
                NAMESPACE_DNS,
                f"{source_file}_{content_type}_{index}"
            )
        )

        payload = {
            "text": chunk,
            "source": str(source_file),
            "content_type": content_type,
            "chunk_index": index,
            **metadata
        }

        point = PointStruct(
            id=point_id,
            vector={
                "dense": dense_embeddings[index].tolist(),
                "sparse": sparse_vector
            },
            payload=payload
        )

        points.append(point)

    if points:
        client.upsert(
            collection_name=collection_name_ingestion,
            points=points,
            wait=True
        )
        print(f"Stored {len(points)} {content_type} chunks in Qdrant.")
    print(f"Stored {len(points)} {content_type} chunks in Qdrant.")




# from uuid import uuid5, NAMESPACE_DNS

# from qdrant_client.models import (PointStruct,SparseVector)

# from app.vectorstore.qdrant_client import (client,COLLECTION_NAME_INGESTION)


# def store_embeddings(chunks,dense_embeddings,sparse_embeddings,source_file):

#     # Check embedding and chunk counts
#     if not (len(chunks) == len(dense_embeddings) == len(sparse_embeddings)):
#         raise ValueError("Chunks and embedding counts do not match.")

#     points = []

#     # Process each chunk
#     for index, chunk in enumerate(chunks):

#         # Get sparse embedding
#         sparse_embedding = sparse_embeddings[index]

#         # Convert sparse embedding into Qdrant format
#         sparse_vector = SparseVector(
#             indices=[
#                 int(token_id)
#                 for token_id in sparse_embedding.keys()
#             ],
#             values=[
#                 float(weight)
#                 for weight in sparse_embedding.values()
#             ]
#         )

#         # Generate unique point ID
#         point_id = str(
#             uuid5(
#                 NAMESPACE_DNS,
#                 f"{source_file}_{index}"
#             )
#         )

#         # Create Qdrant point
#         point = PointStruct(
#             id=point_id,

#             vector={
#                 "dense": dense_embeddings[index].tolist(),
#                 "sparse": sparse_vector
#             },

#             # Store original text and metadata
#             payload={
#                 "text": chunk,
#                 "source": source_file,
#                 "chunk_index": index
#             }
#         )

#         points.append(point)

#     # Store points in Qdrant
#     client.upsert(
#         collection_name=COLLECTION_NAME_INGESTION,
#         points=points
#     )

#     print(f"Successfully stored {len(points)} chunks in Qdrant.")





