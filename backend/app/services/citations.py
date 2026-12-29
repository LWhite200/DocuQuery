import re


def build_citations(answer: str, chunks):

    # Find source labels such as [1], [2], and [3].
    cited_numbers = {

        int(number)

        for number in re.findall(
            r"\[(\d+)\]",
            answer
        )
    }

    citations = []

    for number in sorted(cited_numbers):

        # Ignore invalid source references.
        if number < 1 or number > len(chunks):
            continue

        chunk = chunks[number - 1]

        citations.append({

            "reference": f"[{number}]",

            "filename": chunk.filename,

            "location": chunk.source_location,

            "source": chunk.source,

            "text": chunk.content
        })

    return citations
