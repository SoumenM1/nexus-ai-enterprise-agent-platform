from fastapi import APIRouter,Depends
from pydantic import BaseModel,Field
from app.api.deps import current_user
from app.database.models.user import User
from app.agents.graph import run_agent
router=APIRouter(prefix='/agents',tags=['agents'])
class RunIn(BaseModel): question:str=Field(min_length=1,max_length=4000)
@router.get('')
async def list_agents(user:User=Depends(current_user)):
    return [{"id":"knowledge","name":"Knowledge Agent","description":"Answers using user documents and the LLM"},{"id":"analytics","name":"Analytics Agent","description":"Routes business metric questions"},{"id":"action","name":"Action Agent","description":"Explains available tool actions; no write actions enabled"}]
@router.post('/run')
async def run(data:RunIn,user:User=Depends(current_user)):
    answer,agent=await run_agent(data.question); return {"agent":agent,"answer":answer}
