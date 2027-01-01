from datetime import datetime,timedelta,timezone
import jwt
from pwdlib import PasswordHash
from app.core.config import settings
_hasher=PasswordHash.recommended()
def hash_password(password:str)->str: return _hasher.hash(password)
def verify_password(password:str, hashed:str)->bool: return _hasher.verify(password,hashed)
def create_access_token(subject:str)->str:
    exp=datetime.now(timezone.utc)+timedelta(minutes=settings.ACCESS_TOKEN_MINUTES)
    return jwt.encode({"sub":subject,"exp":exp},settings.JWT_SECRET,algorithm=settings.JWT_ALGORITHM)
def decode_token(token:str)->str:
    data=jwt.decode(token,settings.JWT_SECRET,algorithms=[settings.JWT_ALGORITHM]); return data["sub"]
