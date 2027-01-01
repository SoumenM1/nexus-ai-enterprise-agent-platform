from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.api.deps import current_user
from app.database.connection import get_db
from app.database.models.user import User
from app.database.models.conversation import Conversation,Message
from app.schemas.chat import ChatIn,ChatOut
from app.services.chat_service import chat
router=APIRouter(prefix='/chat',tags=['chat'])
@router.post('',response_model=ChatOut)
async def send(data:ChatIn,user:User=Depends(current_user),db:AsyncSession=Depends(get_db)):
    return await chat(db,user.id,data.message,data.conversation_id,data.use_knowledge)
@router.get('/conversations')
async def conversations(user:User=Depends(current_user),db:AsyncSession=Depends(get_db)):
    rows=(await db.scalars(select(Conversation).where(Conversation.user_id==user.id).order_by(Conversation.created_at.desc()))).all()
    return [{"id":x.id,"title":x.title,"created_at":x.created_at} for x in rows]
@router.get('/conversations/{cid}')
async def conversation(cid:str,user:User=Depends(current_user),db:AsyncSession=Depends(get_db)):
    c=await db.scalar(select(Conversation).where(Conversation.id==cid,Conversation.user_id==user.id))
    if not c: from fastapi import HTTPException; raise HTTPException(404,'Conversation not found')
    msgs=(await db.scalars(select(Message).where(Message.conversation_id==cid).order_by(Message.created_at))).all()
    return {"id":c.id,"title":c.title,"messages":[{"id":m.id,"role":m.role,"content":m.content,"created_at":m.created_at} for m in msgs]}
