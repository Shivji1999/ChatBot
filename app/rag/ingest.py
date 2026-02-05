import os
import chromadb
import requests

OLLAMA_URL = "http://localhost:11434"
EMBED_MODEL = "nomic-embed-text"

chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="knowledge_base")

def embed_text(text: str):
    response = requests.post(
        f"{OLLAMA_URL}/api/embeddings",
        json={"model": EMBED_MODEL, "prompt": text}
    )
    return response.json()["embedding"]

def ingest_docs(folder="data/docs"):
    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()

        embedding = embed_text(text)

        collection.add(
            documents=[text],
            embeddings=[embedding],
            ids=[filename]
        )

if __name__ == "__main__":
    ingest_docs()
