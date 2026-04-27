import os
from dotenv import load_dotenv
from pymongo import MongoClient
from ingestion_pipeline.local_test.metadata.parse_metadata import parse_metadata
from datetime import datetime, timezone

load_dotenv()

client = MongoClient(
    os.getenv("MONGO_URI")
)

db = client["payer_policy_rag"]

collection = db["policy_embeddings"]



def upsert_chunks(source, chunks, embeddings):

    upsert_count = 0
    metadata = parse_metadata(source)

    for i, chunk in enumerate(chunks):

        doc = {
            "source": source,
            "chunk_id": f"{source}_chunk_{i}",

            "document_type": metadata["document_type"],
            "payer": metadata["payer"],
            "effective_date": metadata["effective_date"],

            "version": metadata["effective_date"],
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "text": chunk,
            "embedding": embeddings[i]
        }


        collection.replace_one({"chunk_id": doc["chunk_id"]},doc,upsert=True)

        upsert_count += 1

    print(f"{upsert_count} chunks upserted")