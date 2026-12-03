import os
import uuid
import httpx
from fastmcp import FastMCP
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

QDRANT_URL = os.environ["QDRANT_URL"]
COLLECTION_NAME = os.environ.get("COLLECTION_NAME", "atlas_of_insight")
OLLAMA_URL = os.environ["OLLAMA_URL"].rstrip("/")
EMBEDDING_MODEL = os.environ.get("EMBEDDING_MODEL", "bge-m3")

mcp = FastMCP("qdrant-memory")
qdrant = QdrantClient(url=QDRANT_URL)


def embed_text(text: str) -> list[float]:
    with httpx.Client(timeout=60.0) as client:
        res = client.post(
            f"{OLLAMA_URL}/api/embed",
            json={"model": EMBEDDING_MODEL, "input": text},
        )
        res.raise_for_status()
        data = res.json()
        embeddings = data.get("embeddings") or []
        if not embeddings:
            raise RuntimeError(f"Unexpected embedding response: {data}")
        return embeddings[0]


def ensure_collection(vector_size: int) -> None:
    if not qdrant.collection_exists(COLLECTION_NAME):
        qdrant.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
        )


@mcp.tool()
def store_note(content: str, metadata: dict | None = None) -> str:
    """Store a note or knowledge snippet in Qdrant using Ollama embeddings."""
    vec = embed_text(content)
    ensure_collection(len(vec))
    point_id = str(uuid.uuid4())
    payload = {"text": content, **(metadata or {})}
    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=[PointStruct(id=point_id, vector=vec, payload=payload)],
    )
    return f"Stored point {point_id} in '{COLLECTION_NAME}'."


@mcp.tool()
def search_notes(query: str, limit: int = 5) -> list[dict]:
    """Search similar notes in Qdrant using Ollama embeddings."""
    vec = embed_text(query)
    if not qdrant.collection_exists(COLLECTION_NAME):
        return []
    results = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=vec,
        limit=limit,
        with_payload=True,
    )
    return [
        {
            "id": str(p.id),
            "score": p.score,
            "payload": p.payload,
        }
        for p in results.points
    ]


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
