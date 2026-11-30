from collections import defaultdict

from django.core.management.base import BaseCommand

from rag import vector_store
from rag.chunking.text_spliter import split_text
from rag.embedding.embedder import create_embeddings
# from rag.loading.pdf_loader import PDF_FOLDER, load_pdfs

from rag.loading.pdf_loader import load_pdfs   # PDF_FOLDER removed (Supabase loader)

class Command(BaseCommand):
    # help = "Index internal PDFs from rag/documents/ into ChromaDB."
    help = "Index TXT documents from Supabase Storage into ChromaDB."

    def handle(self, *args, **options):
        self.stdout.write("Fetching TXT files from Supabase Storage...")
        pages = load_pdfs()
        if not pages:
            self.stdout.write(self.style.WARNING("No readable PDF pages found."))
            return

        pages_by_doc = defaultdict(list)
        for page in pages:
            pages_by_doc[page["document_name"]].append(page)

        indexed_docs = 0
        skipped_docs = 0
        total_new_chunks = 0

        for doc_name, doc_pages in pages_by_doc.items():
            chunks = []
            for page in doc_pages:
                for chunk_text in split_text(page["text"]):
                    chunks.append({
                        "text": chunk_text,
                        "document_name": doc_name,
                        "topic": page["topic"],
                        "page_number": page["page_number"],
                    })

            if not chunks:
                self.stdout.write(
                    self.style.WARNING(f"No text chunks generated for '{doc_name}'.")
                )
                continue

            chunk_ids = [f"{doc_name}::chunk_{i}" for i in range(len(chunks))]
            existing_ids = set(
                vector_store.collection.get(ids=chunk_ids, include=[]).get("ids", [])
            )
            pending = [
                (cid, chunk)
                for cid, chunk in zip(chunk_ids, chunks)
                if cid not in existing_ids
            ]

            if not pending:
                self.stdout.write(f"Skipping '{doc_name}' (already indexed).")
                skipped_docs += 1
                continue

            self.stdout.write(
                f"Indexing '{doc_name}' ({len(pending)} new chunks from {len(doc_pages)} pages)..."
            )

            batch_size = 100
            for start in range(0, len(pending), batch_size):
                batch = pending[start : start + batch_size]
                batch_ids = [item[0] for item in batch]
                batch_texts = [item[1]["text"] for item in batch]
                batch_metadatas = [
                    {
                        "document_name": item[1]["document_name"],
                        "topic": item[1]["topic"],
                        "page_number": item[1]["page_number"],
                    }
                    for item in batch
                ]
                embeddings = create_embeddings(batch_texts).tolist()

                vector_store.collection.add(
                    ids=batch_ids,
                    documents=batch_texts,
                    embeddings=embeddings,
                    metadatas=batch_metadatas,
                )
                done = min(start + batch_size, len(pending))
                self.stdout.write(f"  {doc_name}: {done}/{len(pending)} chunks stored")

            indexed_docs += 1
            total_new_chunks += len(pending)

        total_in_collection = vector_store.collection.count()
        self.stdout.write(
            self.style.SUCCESS(
                f"Done. Indexed {indexed_docs} document(s) ({total_new_chunks} new chunks), "
                f"skipped {skipped_docs} document(s). Total chunks in ChromaDB: {total_in_collection}."
            )
        )
