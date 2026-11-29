from pathlib import Path
from pypdf import PdfReader

BASE_DIR = Path(__file__).resolve().parent.parent
PDF_FOLDER = BASE_DIR / "documents"

TOPIC_BY_FILENAME = {
    "indian_constitution.pdf": "Indian Constitution",
}


def load_pdfs():
    """Extract non-empty text pages from PDFs in rag/documents/."""
    documents = []

    for pdf_file in sorted(PDF_FOLDER.glob("*.pdf")):
        topic = TOPIC_BY_FILENAME.get(
            pdf_file.name,
            pdf_file.stem.replace("_", " ").title(),
        )
        reader = PdfReader(pdf_file)

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if text.strip():
                documents.append({
                    "text": text,
                    "document_name": pdf_file.name,
                    "topic": topic,
                    "page_number": page_number,
                })

    return documents
