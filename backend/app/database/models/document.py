import uuid
from datetime import datetime,timezone
from sqlalchemy import String,DateTime,ForeignKey,Text,Integer
from sqlalchemy.orm import Mapped,mapped_column
from app.database.connection import Base
class Document(Base):
    __tablename__="documents"
    id:Mapped[str]=mapped_column(String(36),primary_key=True,default=lambda:str(uuid.uuid4()))
    user_id:Mapped[str]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
    filename:Mapped[str]=mapped_column(String(255)); content_type:Mapped[str]=mapped_column(String(120),default="text/plain")
    status:Mapped[str]=mapped_column(String(30),default="processed"); created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
class DocumentChunk(Base):
    __tablename__="document_chunks"
    id:Mapped[str]=mapped_column(String(36),primary_key=True,default=lambda:str(uuid.uuid4()))
    document_id:Mapped[str]=mapped_column(ForeignKey("documents.id",ondelete="CASCADE"),index=True)
    user_id:Mapped[str]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
    content:Mapped[str]=mapped_column(Text); embedding_json:Mapped[str]=mapped_column(Text,default="[]"); chunk_index:Mapped[int]=mapped_column(Integer,default=0)
