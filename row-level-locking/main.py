from database import async_session ,TestTable
from fastapi import FastAPI ,Request 
from sqlalchemy import update
import uvicorn
import asyncio

app = FastAPI()

@app.post("/update-obj")
async def insert_record(request:Request):
    
    async with async_session() as session:
        stmt = update(TestTable).where(TestTable.id == 1).values(count = TestTable.count + 1)
        print( "X-lock acquired" )
        await session.execute(stmt)
        await asyncio.sleep( 0.1 )  ##simulate some processing time
        await session.commit()      ##row-level lock released here

    return {"status":"success"}
        
    
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080 ,reload = True)