
from pathlib import Path
import os

import chromadb
from django.conf import settings

database_path = os.getenv("CHROMA_DB_PATH", str(Path(settings.BASE_DIR) / "chroma_db"))
client = chromadb.PersistentClient(path=str(database_path))

collection = client.get_or_create_collection(
    name="docmind_documents"
)
