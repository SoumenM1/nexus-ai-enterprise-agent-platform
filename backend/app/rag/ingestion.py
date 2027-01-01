import json
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models.document import Document,DocumentChunk
from app.rag.chunking import chunk_text
from app.rag.embeddings import embed_texts
async def ingest(db:AsyncSession,user_id:str,filename:str,content_type:str,text:str)->Document:
    doc=Document(user_id=user_id,filename=filename,content_type=content_type,status='processing'); db.add(doc); await db.flush()
    chunks=chunk_text(text)
    vectors=embed_texts(chunks) if chunks else []
    for i,chunk in enumerate(chunks): db.add(DocumentChunk(document_id=doc.id,user_id=user_id,content=chunk,embedding_json=json.dumps(vectors[i]),chunk_index=i))
    doc.status='processed' if chunks else 'empty'; await db.commit(); await db.refresh(doc); return doc
