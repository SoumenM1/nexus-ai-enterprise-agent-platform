import json,math
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models.document import DocumentChunk,Document
from app.rag.embeddings import embed_texts
def cosine(a,b):
    den=math.sqrt(sum(x*x for x in a)*sum(x*x for x in b)) or 1
    return sum(x*y for x,y in zip(a,b))/den
async def retrieve(db:AsyncSession,user_id:str,query:str,limit:int=4)->list[dict]:
    qvec=embed_texts([query])[0]
    rows=(await db.execute(select(DocumentChunk,Document.filename).join(Document,Document.id==DocumentChunk.document_id).where(DocumentChunk.user_id==user_id))).all()
    ranked=sorted(rows,key=lambda row:cosine(qvec,json.loads(row[0].embedding_json)),reverse=True)[:limit]
    return [{"text":r[0].content,"filename":r[1],"score":round(cosine(qvec,json.loads(r[0].embedding_json)),4)} for r in ranked]
