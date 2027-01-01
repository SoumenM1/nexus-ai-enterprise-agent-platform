from pydantic import BaseModel,EmailStr,Field
class RegisterIn(BaseModel): email:EmailStr; password:str=Field(min_length=10,max_length=128); full_name:str=Field(default="",max_length=120)
class LoginIn(BaseModel): email:EmailStr; password:str
class TokenOut(BaseModel): access_token:str; token_type:str="bearer"
class UserOut(BaseModel): id:str; email:str; full_name:str
