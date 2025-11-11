from sqlalchemy.ext.asyncio import AsyncSession ,create_async_engine
from sqlalchemy.orm import sessionmaker ,declarative_base
from sqlalchemy import Column ,Integer
import asyncio

DATABASE_URL = "mysql+asyncmy://root:Gd%402004dec@localhost/conn_test?charset=utf8mb4"

Base = declarative_base()

async_engine = create_async_engine(
    DATABASE_URL, 
    echo = False,
    pool_size = 40,
    max_overflow = 10, 
    pool_timeout = 20,
    pool_recycle = 1800 
)

async_session = sessionmaker(
    async_engine,
    class_ = AsyncSession,
    expire_on_commit = False
)

class TestTable(Base):
    __tablename__ = "test_table"
    id = Column(Integer, primary_key=True ,autoincrement=True)
    count = Column(Integer ,default=0)
    
async def init_db():
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

if __name__ == "__main__": 
    asyncio.run(init_db())