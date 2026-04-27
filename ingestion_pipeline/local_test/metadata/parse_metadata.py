def parse_metadata(filename):

    # remove .pdf
    name = filename.replace(".pdf", "")

    parts = name.split("_")

    return {
        "document_type": f"{parts[0]}_{parts[1]}",
        "payer": parts[2],
        "effective_date": parts[3]
    }