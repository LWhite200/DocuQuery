def chunk_pages(pages, chunk_size=180, overlap=30):

    chunks = []

    for page in pages:

        words = page["text"].split()

        start = 0

        while start < len(words):

            end = start + chunk_size

            chunk_text = " ".join(words[start:end])

            if chunk_text.strip():

                chunks.append({
                    "content": chunk_text,
                    "location": page["location"]
                })

            # Move forward while retaining some previous words.
            start += chunk_size - overlap

    return chunks
