_model=None
def embed_texts(texts:list[str])->list[list[float]]:
    global _model
    from sentence_transformers import SentenceTransformer
    if _model is None:
        from app.core.config import settings
        _model=SentenceTransformer(settings.EMBEDDING_MODEL)
    return _model.encode(texts,normalize_embeddings=True).tolist()
