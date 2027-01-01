from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException
from app.database.models.conversation import Conversation,Message
from app.agents.graph import run_agent
from app.rag.retrieval import retrieve
from app.rag.citations import format_context
from app.core.config import settings
async def chat(db:AsyncSession,user_id:str,message:str,conversation_id:str|None,use_knowledge:bool=True):
    if conversation_id:
        conv=await db.scalar(select(Conversation).where(Conversation.id==conversation_id,Conversation.user_id==user_id))
        if not conv: raise HTTPException(404,'Conversation not found')
    else:
        conv=Conversation(user_id=user_id,title=message[:70]); db.add(conv); await db.flush()
    db.add(Message(conversation_id=conv.id,role='user',content=message)); await db.flush()
    context=''; citations=[]
    if use_knowledge and settings.RAG_ENABLED:
        try: items=await retrieve(db,user_id,message); context,citations=format_context(items)
        except Exception: context=''; citations=[]
    answer,route=await run_agent(message,context,citations)
    db.add(Message(conversation_id=conv.id,role='assistant',content=answer)); await db.commit()
    return {"conversation_id":conv.id,"answer":answer,"citations":citations,"agent":route}
