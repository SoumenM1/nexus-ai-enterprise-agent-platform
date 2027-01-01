from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database.connection import get_db
from app.database.models.user import User
from app.schemas.auth import RegisterIn,LoginIn,TokenOut,UserOut
from app.core.security import hash_password,verify_password,create_access_token
from app.api.deps import current_user
router=APIRouter(prefix="/auth",tags=["auth"])
@router.post('/register',response_model=TokenOut)
async def register(data:RegisterIn,db:AsyncSession=Depends(get_db)):
    email=data.email.lower()
    if await db.scalar(select(User).where(User.email==email)): raise HTTPException(409,"Email already registered")
    user=User(email=email,full_name=data.full_name,password_hash=hash_password(data.password)); db.add(user); await db.commit(); await db.refresh(user)
    return TokenOut(access_token=create_access_token(user.id))
@router.post('/login',response_model=TokenOut)
async def login(data:LoginIn,db:AsyncSession=Depends(get_db)):
    user=await db.scalar(select(User).where(User.email==data.email.lower()))
    if not user or not verify_password(data.password,user.password_hash): raise HTTPException(401,"Incorrect email or password")
    return TokenOut(access_token=create_access_token(user.id))
@router.get('/me',response_model=UserOut)
async def me(user:User=Depends(current_user)): return UserOut(id=user.id,email=user.email,full_name=user.full_name)
