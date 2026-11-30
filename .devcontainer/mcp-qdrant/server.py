import os
import uuid
import httpx
from fastmcp import FastMCP
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

QDRANT_URL = os.getenv("QDRANT_URL", "http://qdrant:6333")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "atlas_of_insight")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://docker.internal")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "bge-m3")

mcp = FastMCP("atlas-qdrant")
qdrant = QdrantClient(url=QDRANT_URL)


def get_embedding(text: str) -> list[float]:
    resp = httpx.post(
        f"{OLLAMA_URL}/api/embed",
        json={"model": EMBEDDING_MODEL, "input": text},
        timeout=60.0,
    )
    resp.raise_for_status()
    return resp.json()["embeddings"][0]


def ensure_collection(vector_size: int) -> None:
    if not qdrant.collection_exists(COLLECTION_NAME):
        qdrant.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
        )


@mcp.tool()
def qdrant_find(query: str, limit: int = 5) -> str:
    vector = get_embedding(query)
    if not qdrant.collection_exists(COLLECTION_NAME):
        return "Collection is empty. No knowledge stored yet."

    hits = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=vector,
        limit=limit,
    ).points

    if not hits:
        return "No matching documents found."

    results = []
    for i, hit in enumerate(hits, 1):
        payload = hit.payload or {}
        content = payload.get("document") or payload.get("text") or str(payload)
        meta = payload.get("metadata", {})
        results.append(f"[{i}] (score: {hit.score:.3f}) {meta}\n{content}")
    return "\n\n---\n\n".join(results)


@mcp.tool()
def qdrant_store(information: str, metadata: dict | None = None) -> str:
    vector = get_embedding(information)
    ensure_collection(len(vector))

    point = PointStruct(
        id=str(uuid.uuid4()),
        vector=vector,
        payload={
            "document": information,
            "metadata": metadata or {},
        },
    )
    qdrant.upsert(collection_name=COLLECTION_NAME, points=[point])
    return f"Successfully stored insight into '{COLLECTION_NAME}'."


if __name__ == "__main__":
    mcp.run(transport="sse", host="0.0.0.0", port=8000)
