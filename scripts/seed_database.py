import asyncio
from app.database.connection import SessionLocal
from app.database.models.user import User
from app.core.security import hash_password
async def main():
    async with SessionLocal() as db:
        db.add(User(email='demo@nexus.local',full_name='Nexus Demo',password_hash=hash_password('ChangeMe12345!'))); await db.commit()
if __name__=='__main__': asyncio.run(main())
