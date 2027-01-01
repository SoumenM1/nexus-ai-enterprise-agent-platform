import uuid
from datetime import datetime,timezone
from sqlalchemy import String,DateTime,ForeignKey,Text
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.database.connection import Base
class Conversation(Base):
    __tablename__="conversations"
    id:Mapped[str]=mapped_column(String(36),primary_key=True,default=lambda:str(uuid.uuid4()))
    user_id:Mapped[str]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
    title:Mapped[str]=mapped_column(String(200),default="New conversation")
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
    messages:Mapped[list["Message"]]=relationship(back_populates="conversation",cascade="all, delete-orphan")
class Message(Base):
    __tablename__="messages"
    id:Mapped[str]=mapped_column(String(36),primary_key=True,default=lambda:str(uuid.uuid4()))
    conversation_id:Mapped[str]=mapped_column(ForeignKey("conversations.id",ondelete="CASCADE"),index=True)
    role:Mapped[str]=mapped_column(String(20)); content:Mapped[str]=mapped_column(Text)
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
    conversation:Mapped[Conversation]=relationship(back_populates="messages")
