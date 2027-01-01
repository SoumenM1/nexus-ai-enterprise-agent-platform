from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.database.connection import engine,Base
from app.database import models
from app.api.v1 import auth,chat,documents,agents,analytics
@asynccontextmanager
async def lifespan(app):
    # Alembic is the deployment schema authority; create_all keeps first local SQLite boot simple.
    if settings.ENVIRONMENT=='development':
        async with engine.begin() as conn: await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()
app=FastAPI(title=settings.APP_NAME,version='1.0.0',lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=settings.cors_list,allow_credentials=True,allow_methods=['GET','POST','DELETE'],allow_headers=['Authorization','Content-Type'])
app.include_router(auth.router,prefix=settings.API_PREFIX); app.include_router(chat.router,prefix=settings.API_PREFIX); app.include_router(documents.router,prefix=settings.API_PREFIX); app.include_router(agents.router,prefix=settings.API_PREFIX); app.include_router(analytics.router,prefix=settings.API_PREFIX)
@app.get('/health')
async def health(): return {"status":"ok","service":"nexus-ai-api"}
