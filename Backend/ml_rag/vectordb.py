# import chromadb

# client = chromadb.PersistentClient(path="chroma_db")

# collection = client.get_or_create_collection(name="chat_reply_model")

import chromadb
from pathlib import Path

# Always resolves to ml_rag/chroma_db regardless of how/where this module is imported
DB_PATH = Path(__file__).resolve().parent / "chroma_db"

client = chromadb.PersistentClient(path=str(DB_PATH))
collection = client.get_or_create_collection(name="chat_reply_model")

print(f"[vectordb] using DB at: {DB_PATH}")  # add temporarily to confirm
print(f"[vectordb] collection count: {collection.count()}")