import aiohttp
import asyncio

async def call_endpoint(session ,url):
    async with session.post(url) as response:
        resp = await response.json()
        print(f"Response: {resp}")
        
async def main():
    
    request_count = 100
    url = "http://localhost:8080/update-obj"
    print("Starting concurrent requests...")

    async with aiohttp.ClientSession() as session:
        coros = [call_endpoint(session, url) for _ in range(request_count)]
        for coro in asyncio.as_completed(coros):
            await coro
        print("All requests completed.")

if __name__ == "__main__":
    asyncio.run(main())
        