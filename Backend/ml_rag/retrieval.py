# import json

# from .embedding import create_embedding
# from .vectordb import collection


# def get_reply_suggestion(message: str):

#     embedding = create_embedding(message)

#     results = collection.query(
#         query_embeddings=[embedding],
#         n_results=3
#     )

#     suggestions = []

#     metadatas = results["metadatas"][0]

#     for metadata in metadatas:

#         replies = json.loads(
#             metadata["replies"]
#         )

#         suggestions.extend(replies)

#     suggestions = list(dict.fromkeys(suggestions))

#     return suggestions[:5]

import json
from ml_rag.embedding import create_embedding
from ml_rag.vectordb import collection


def get_reply_suggestion(message: str) -> list[str]:
    try:
        count = collection.count()
        print(f"[retrieval] collection has {count} documents")  # ← add this temporarily

        if count == 0:
            print("[retrieval] collection is empty — did ingest.py run successfully?")
            return []

        # Cap n_results to what's actually in the collection
        n = min(3, count)

        embedding = create_embedding(message)
        results = collection.query(
            query_embeddings=[embedding],
            n_results=n
        )

        metadatas = results.get("metadatas", [[]])[0]
        if not metadatas:
            return []

        suggestions = []
        for metadata in metadatas:
            replies = json.loads(metadata["replies"])
            suggestions.extend(replies)

        return list(dict.fromkeys(suggestions))[:5]

    except Exception as e:
        print(f"[retrieval] error: {e}")
        return []

# from .language_detector import detect_language
# from .translator import translate_text

# def get_reply_suggestion(message: str):

#     user_lang = detect_language(message)

#     embedding = create_embedding(message)

#     results = collection.query(
#         query_embeddings=[embedding],
#         n_results=3
#     )

#     suggestions = []

#     metadatas = results["metadatas"][0]

#     for metadata in metadatas:

#         replies = json.loads(
#             metadata["replies"]
#         )

#         suggestions.extend(replies)

#     suggestions = list(dict.fromkeys(suggestions))

#     suggestions = suggestions[:5]

#     # Translate replies back
#     translated = []

#     for suggestion in suggestions:

#         translated.append(
#             translate_text(
#                 suggestion,
#                 user_lang
#             )
#         )

#     return translated