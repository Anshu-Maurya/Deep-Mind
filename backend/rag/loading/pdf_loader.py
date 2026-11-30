# from pathlib import Path
# from pypdf import PdfReader


# BASE_DIR = Path(__file__).resolve().parent.parent
# PDF_FOLDER = BASE_DIR / "documents"

# TOPIC_BY_FILENAME = {
#     "indian_constitution.pdf": "Indian Constitution",
# }


# def load_pdfs():
#     """Extract non-empty text pages from PDFs in rag/documents/."""
#     documents = []

#     for pdf_file in sorted(PDF_FOLDER.glob("*.pdf")):
#         topic = TOPIC_BY_FILENAME.get(
#             pdf_file.name,
#             pdf_file.stem.replace("_", " ").title(),
#         )
#         reader = PdfReader(pdf_file)

#         for page_number, page in enumerate(reader.pages, start=1):
#             text = page.extract_text() or ""
#             if text.strip():
#                 documents.append({
#                     "text": text,
#                     "document_name": pdf_file.name,
#                     "topic": topic,
#                     "page_number": page_number,
#                 })

#     return documents
import os
from supabase import create_client
BUCKET_NAME = "documents"
def load_pdfs():
    """
    Read TXT documents from Supabase Storage.
    Local PDF loading is disabled.
    """
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")
    if not supabase_url or not supabase_key:
        raise ValueError("SUPABASE_URL or SUPABASE_KEY is missing in .env")
    supabase = create_client(supabase_url, supabase_key)
    # List files from Supabase bucket
    files = supabase.storage.from_(BUCKET_NAME).list()
    documents = []
    for file in files:
        file_name = file.get("name", "")
        # Only read TXT files
        if not file_name.lower().endswith(".txt"):
            continue
        # Download file from Supabase
        file_data = supabase.storage.from_(BUCKET_NAME).download(file_name)
        text = file_data.decode("utf-8")
        if text.strip():
            documents.append({
                "text": text,
                "document_name": file_name,
                "topic": file_name.replace("_", " ").replace(".txt", "").title(),
                "page_number": 1,
            })
    return documents