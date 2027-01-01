from fastapi import Depends,HTTPException,status
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database.connection import get_db
from app.database.models.user import User
from app.core.security import decode_token
bearer=HTTPBearer(auto_error=False)
async def current_user(creds:HTTPAuthorizationCredentials|None=Depends(bearer),db:AsyncSession=Depends(get_db))->User:
    if not creds: raise HTTPException(status_code=401,detail="Authentication required")
    try: uid=decode_token(creds.credentials)
    except Exception: raise HTTPException(status_code=401,detail="Invalid or expired token")
    user=await db.scalar(select(User).where(User.id==uid,User.is_active==True))
    if not user: raise HTTPException(status_code=401,detail="User not found or inactive")
    return user
