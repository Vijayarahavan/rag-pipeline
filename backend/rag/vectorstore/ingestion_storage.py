
from rag.vectorstore.vector_storage import store_embeddings


def store_document_embeddings(extracted_data, source_file,collection_name_ingestion):

    content_categories = {
        "text": {
            "chunks": "text_chunks",
            "dense": "text_dense_embeddings",
            "sparse": "text_sparse_embeddings"
        },

        "table": {
            "chunks": "table_chunks",
            "dense": "table_dense_embeddings",
            "sparse": "table_sparse_embeddings"
        },

        "form": {
            "chunks": "form_chunks",
            "dense": "form_dense_embeddings",
            "sparse": "form_sparse_embeddings"
        },

        "image": {
            "chunks": "image_chunks",
            "dense": "image_dense_embeddings",
            "sparse": "image_sparse_embeddings"
        },

        "technical_content": {
            "chunks": "technical_content_chunks",
            "dense": "technical_dense_embeddings",
            "sparse": "technical_sparse_embeddings"
        }
    }

    for content_type, keys in content_categories.items():

        chunks = extracted_data.get(keys["chunks"], [])

        if not chunks:
            continue

        store_embeddings(
            collection_name_ingestion,
            chunks=chunks,
            dense_embeddings=extracted_data[keys["dense"]],
            sparse_embeddings=extracted_data[keys["sparse"]],
            source_file=source_file,
            content_type=content_type,
            )
