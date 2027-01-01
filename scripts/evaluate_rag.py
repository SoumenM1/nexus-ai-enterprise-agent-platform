"""Tiny offline chunking smoke check. Extend with labelled question/context/answer datasets."""
from app.rag.chunking import chunk_text
samples=['NexusAI uses retrieval augmented generation.','PostgreSQL stores application data.']
for s in samples: print(len(chunk_text(s)), 'chunk(s)')
