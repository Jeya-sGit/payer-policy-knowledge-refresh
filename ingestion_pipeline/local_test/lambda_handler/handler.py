import json

from ingestion_pipeline.local_test.s3_reader.read_policy_file import read_policy_file
from ingestion_pipeline.local_test.chunking.chunk_policy import chunk_policy
from ingestion_pipeline.local_test.embeddings.gemini_embedding import get_embedding
from ingestion_pipeline.local_test.mongo_upsert.upsert_chunks import upsert_chunks

def lambda_handler(event):

    record = event["Records"][0]

    object_key = record["s3"]["object"]["key"]

    print("Object:", object_key)

    policy_text = read_policy_file(object_key)

    chunks = chunk_policy(policy_text)

    print("\nChunks:\n")

    all_embeddings = []

    for i, chunk in enumerate(chunks, start=1):

        print(f"\nChunk {i}")
        print(chunk)

        embedding = get_embedding(chunk)

        all_embeddings.append(embedding)

        print("Embedding dimensions:",len(embedding))

        print("-----")


    upsert_chunks(object_key, chunks, all_embeddings)

if __name__ == "__main__":

    with open("ingestion_pipeline/local_test/events/sample_s3_event.json") as f:
        event = json.load(f)

    lambda_handler(event)