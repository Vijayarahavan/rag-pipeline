from qdrant_client import QdrantClient

# Connect to Qdrant Server
client = QdrantClient(
    url="http://localhost:6333"
)

# Define collection name
COLLECTION_NAME = "File Handling"

print("Connecting to Qdrant Server...")

# Check connection
collections = client.get_collections()

print("Qdrant connected successfully!")
print("Available collections:", collections)
