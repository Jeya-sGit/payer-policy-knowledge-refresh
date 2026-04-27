import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

client = MongoClient(
    os.getenv("MONGO_URI")
)

db = client["payer_policy_rag"]

collection = db["policy_embeddings"]


def upsert_chunks(source, chunks, embeddings):

    upsert_count = 0

    for i, chunk in enumerate(chunks):

        doc = {
            "source": source,
            "chunk_id": f"{source}_chunk_{i}",

            "document_type": "coverage_policy",
            "payer": "Aetna",
            "effective_date": "2026-Q1",

            "text": chunk,
            "embedding": embeddings[i]
        }


        collection.replace_one({"chunk_id": doc["chunk_id"]},doc,upsert=True)

        upsert_count += 1

    print(f"{upsert_count} chunks upserted")