from pydantic import BaseModel,Field
class ChatIn(BaseModel): message:str=Field(min_length=1,max_length=12000); conversation_id:str|None=None; use_knowledge:bool=True
class ChatOut(BaseModel): conversation_id:str; answer:str; citations:list[dict]=[]; agent:str="supervisor"
