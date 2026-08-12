import json
from pathlib import Path
from embedding import create_embedding
from vectordb import collection

data_path = Path(__file__).parent.parent / "data" / "chat_data.json"

with open(data_path, "r", encoding="utf-8") as f:
    data = json.load(f)

dataset = data["dataset"]
print(f"[ingest] loaded {len(dataset)} items from JSON")

for item in dataset:
    try:
        embedding = create_embedding(item["embedding_query"])
        collection.add(
            ids=[str(item["id"])],
            embeddings=[embedding],
            documents=[item["incoming_message"]],
            metadatas=[{
                "category": item["category"],
                "sentiment": item["sentiment"],
                "replies": json.dumps(item["suggested_replies"])
            }]
        )
        print(f"[ingest] inserted id={item['id']}")
    except Exception as e:
        print(f"[ingest] FAILED id={item['id']}: {e}")

print(f"[ingest] done. final count: {collection.count()}")