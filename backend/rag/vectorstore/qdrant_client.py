import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Connect to Qdrant Server
client = QdrantClient(
    url=os.getenv("QDRANT_URL")
)

# Collection names
COLLECTION_NAME_INGESTION = os.getenv("COLLECTION_NAME_INGESTION")
COLLECTION_NAME_RETRIEVAL = os.getenv("COLLECTION_NAME_RETRIEVAL")

print("Connecting to Qdrant Server...")

# Check connection
collections = client.get_collections()

print("Qdrant connected successfully!")
print("Available collections:", collections)