from fastapi import APIRouter,Depends,UploadFile,File,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.api.deps import current_user
from app.database.connection import get_db
from app.database.models.user import User
from app.database.models.document import Document,DocumentChunk
from app.rag.loaders import extract_text
from app.rag.ingestion import ingest
from app.core.config import settings
router=APIRouter(prefix='/documents',tags=['documents'])
@router.post('')
async def upload(file:UploadFile=File(...),user:User=Depends(current_user),db:AsyncSession=Depends(get_db)):
    data=await file.read(settings.MAX_UPLOAD_MB*1024*1024+1)
    if len(data)>settings.MAX_UPLOAD_MB*1024*1024: raise HTTPException(413,'File too large')
    try: text=extract_text(file.filename or 'upload.txt',file.content_type or 'text/plain',data)
    except ValueError as e: raise HTTPException(415,str(e))
    if not text.strip(): raise HTTPException(422,'No readable text found in file')
    doc=await ingest(db,user.id,file.filename or 'upload.txt',file.content_type or 'text/plain',text)
    return {"id":doc.id,"filename":doc.filename,"status":doc.status}
@router.get('')
async def list_docs(user:User=Depends(current_user),db:AsyncSession=Depends(get_db)):
    docs=(await db.scalars(select(Document).where(Document.user_id==user.id).order_by(Document.created_at.desc()))).all()
    return [{"id":d.id,"filename":d.filename,"status":d.status,"created_at":d.created_at} for d in docs]
@router.delete('/{doc_id}')
async def delete_doc(doc_id:str,user:User=Depends(current_user),db:AsyncSession=Depends(get_db)):
    doc=await db.scalar(select(Document).where(Document.id==doc_id,Document.user_id==user.id))
    if not doc: raise HTTPException(404,'Document not found')
    await db.delete(doc); await db.commit(); return {"deleted":True}
