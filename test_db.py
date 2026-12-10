import asyncio
from sqlalchemy import text
from backend.app.core.database import engine

async def test_connection():
    try:
        # Open a connection from the engine
        async with engine.connect() as conn:
            # Run a simple query to get the current database time
            result = await conn.execute(text("SELECT now()"))
            print("Successfully connected to the database!")
            print(f"Current database time: {result.scalar()}")
    except Exception as e:
        print(f"Failed to connect: {e}")
    finally:
        # Properly dispose of the engine connection pool
        await engine.dispose()

if __name__ == "__main__":
    asyncio.run(test_connection())