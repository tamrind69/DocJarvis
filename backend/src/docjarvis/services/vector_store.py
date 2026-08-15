from uuid import uuid4

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct


from docjarvis.paths import QDRANT_DIR


client = QdrantClient(path=QDRANT_DIR)

EMBEDDING_DIM = 384
COLLECTION_NAME = "documents"


def initialize_collection() -> None:
    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=EMBEDDING_DIM,
                distance=Distance.COSINE,
            ),
        )


def store_chunks(
    chunks: list[str],
    embeddings: list[list[float]],
    document_id: str,
    filename: str,
) -> None:
    points = []

    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        points.append(
            PointStruct(
                id=str(uuid4()),
                vector=embedding,
                payload={
                    "text": chunk,
                    "document_id": document_id,
                    "filename": filename,
                    "chunk_index": i,
                },
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
    )


def search_chunks(
    embedding: list[float],
    limit: int = 5,
):
    return client.query_points(
        collection_name=COLLECTION_NAME,
        query=embedding,
        limit=limit,
    ).points