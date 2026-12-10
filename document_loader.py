from pypdf import PdfReader


def load_and_split_pdf(file_path):
    reader = PdfReader(file_path)
    chunks = []

    for page_number, page in enumerate(reader.pages):
        text = page.extract_text() or ""

        if text.strip():
            chunks.append({
                "page": page_number + 1,
                "text": text
            })

    return chunks