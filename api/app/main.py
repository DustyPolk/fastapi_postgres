from fastapi import FastAPI
import os, psycopg

app = FastAPI()

@app.get("/health")
async def health():
    dsn = os.getenv("DATABASE_URL", "postgresql://appuser:apppass@db:5432/appdb")
    try:
        async with await psycopg.AsyncConnection.connect(dsn) as aconn:
            async with aconn.cursor() as cur:
                await cur.execute("SELECT 1;")
                await cur.fetchone()
        return {"status": "ok"}
    except Exception as e:
        return {"status": "degraded", "error": str(e)}

@app.get("/")
def root():
    return {"message": "Hello from FastAPI + Postgres!"}
