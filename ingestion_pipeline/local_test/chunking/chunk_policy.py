def chunk_policy(text,chunk_size=120,overlap=30):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        # move forward but keep overlap
        start = end - overlap

    return chunks