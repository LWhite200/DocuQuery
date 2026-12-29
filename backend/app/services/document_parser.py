from io import BytesIO

from pypdf import PdfReader


# Extract text from every page of a PDF.
def extract_pdf(file_bytes: bytes):

    reader = PdfReader(BytesIO(file_bytes))

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():

            pages.append({
                "text": text,
                "location": f"Page {page_number}"
            })

    return pages


# Extract paragraphs from a Markdown document.
def extract_markdown(file_bytes: bytes):

    content = file_bytes.decode("utf-8")

    paragraphs = [
        paragraph.strip()
        for paragraph in content.split("\n\n")
        if paragraph.strip()
    ]

    return [
        {
            "text": paragraph,
            "location": f"Paragraph {index}"
        }
        for index, paragraph in enumerate(paragraphs, start=1)
    ]
