from qdrant_client.models import (Distance,VectorParams,SparseVectorParams)
from qdrant_client.models import (CreateAlias,CreateAliasOperation,DeleteAlias,DeleteAliasOperation)

from rag.vectorstore.qdrant_client import client


def create_collection(collection_name_ingestion):

    if client.collection_exists(collection_name_ingestion):
        print(f"Collection '{collection_name_ingestion}' already exists.")
        return

    client.create_collection(
        collection_name=collection_name_ingestion,

        vectors_config={
            "dense": VectorParams(
                size=1024,
                distance=Distance.COSINE
            )
        },

        sparse_vectors_config={
            "sparse": SparseVectorParams()
        }
    )

    print(f"Collection '{collection_name_ingestion}' created successfully.")



def switch_collection_alias(logical_collection, new_collection):

    # Get existing aliases
    aliases = client.get_aliases().aliases

    # Find the existing alias
    old_collection = None

    for alias in aliases:
        if alias.alias_name == logical_collection:
            old_collection = alias.collection_name
            break

    if old_collection:

        # Switch the alias to the new collection
        client.update_collection_aliases(
            change_aliases_operations=[
                DeleteAliasOperation(
                    delete_alias=DeleteAlias(
                        alias_name=logical_collection
                    )
                ),
                CreateAliasOperation(
                    create_alias=CreateAlias(
                        collection_name=new_collection,
                        alias_name=logical_collection
                    )
                )
            ]
        )

        print(f"Alias switched to '{new_collection}'.")

        # Delete the old physical collection
        if old_collection != new_collection:
            client.delete_collection(old_collection)

            print(f"Old collection '{old_collection}' deleted successfully.")

    else:

        # Create alias for the first upload
        client.update_collection_aliases(
            change_aliases_operations=[
                CreateAliasOperation(
                    create_alias=CreateAlias(
                        collection_name=new_collection,
                        alias_name=logical_collection
                    )
                )
            ]
        )

        print(f"Alias '{logical_collection}' created for '{new_collection}'.")
















# def create_temp_collection(collection_name):

#     temp_collection = f"{collection_name}_temp"

#     # Remove an incomplete temporary collection from an earlier attempt.
#     if client.collection_exists(temp_collection):
#         client.delete_collection(temp_collection)

#     # Create a fresh temporary collection.
#     create_collection(temp_collection)

#     return temp_collection