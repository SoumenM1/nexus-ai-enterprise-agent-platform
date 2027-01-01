from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select,func
from app.api.deps import current_user
from app.database.connection import get_db
from app.database.models.user import User
from app.database.models.conversation import Conversation,Message
from app.database.models.document import Document
router=APIRouter(prefix='/analytics',tags=['analytics'])
@router.get('/overview')
async def overview(user:User=Depends(current_user),db:AsyncSession=Depends(get_db)):
    conversations=await db.scalar(select(func.count()).select_from(Conversation).where(Conversation.user_id==user.id)) or 0
    messages=await db.scalar(select(func.count()).select_from(Message).join(Conversation).where(Conversation.user_id==user.id)) or 0
    documents=await db.scalar(select(func.count()).select_from(Document).where(Document.user_id==user.id)) or 0
    return {"conversations":conversations,"messages":messages,"documents":documents,"agents":3}
