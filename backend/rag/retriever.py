from rag.chroma_client import collection
from rag.embedder import generate_embedding

import uuid


# ---------- STORE CHUNKS ---------- #

def store_chunks(topic, chunks):

    for chunk in chunks:

        embedding = generate_embedding(chunk)

        collection.add(

            ids=[str(uuid.uuid4())],

            documents=[chunk],

            embeddings=[embedding],

            metadatas=[
                {
                    "topic": topic.lower()
                }
            ]
        )


# ---------- RETRIEVE CHUNKS ---------- #

def retrieve_chunks(topic):

    results = collection.get(

        where={
            "topic": topic.lower()
        }
    )

    documents = results.get("documents")

    if not documents:

        return []

    return documents