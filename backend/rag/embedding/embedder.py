_model = None


def get_model():
    """Lazily load and cache the SentenceTransformer model on first use."""
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer

        try:
            _model = SentenceTransformer("all-MiniLM-L6-v2", local_files_only=True)
        except Exception:
            _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def create_embeddings(chunks):
    """Generate embeddings using the lazily loaded model."""
    return get_model().encode(chunks)
