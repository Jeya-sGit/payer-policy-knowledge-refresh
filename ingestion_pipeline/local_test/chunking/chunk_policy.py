def chunk_policy(text, chunk_size=120):

    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk_text = text[start:end]

        chunks.append(chunk_text)

        start = end

    return chunks