def read_policy_file(object_key):

   
    file_path = f"ingestion_pipeline/local_test/events/{object_key.replace('.pdf','.txt')}"

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    return content