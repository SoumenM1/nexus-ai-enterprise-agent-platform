from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    model_config=SettingsConfigDict(env_file=(".env", "../.env"), extra="ignore")
    APP_NAME:str="NexusAI"; ENVIRONMENT:str="development"; API_PREFIX:str="/api/v1"
    DATABASE_URL:str="sqlite+aiosqlite:///./nexus.db"
    JWT_SECRET:str="unsafe-development-secret-change-me-please"; JWT_ALGORITHM:str="HS256"; ACCESS_TOKEN_MINUTES:int=60
    GROQ_API_KEY:str=""; GROQ_MODEL:str="llama-3.3-70b-versatile"; CORS_ORIGINS:str="http://localhost:3000"
    REDIS_URL:str="redis://localhost:6379/0"; RAG_ENABLED:bool=True; EMBEDDING_MODEL:str="sentence-transformers/all-MiniLM-L6-v2"; MAX_UPLOAD_MB:int=10
    @property
    def cors_list(self): return [x.strip() for x in self.CORS_ORIGINS.split(',') if x.strip()]
settings=Settings()
