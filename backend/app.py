import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg2

app = FastAPI(title="3-Tier DevOps API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://appuser:apppassword@localhost:5432/appdb"
)

def get_connection():
    return psycopg2.connect(DATABASE_URL)

@app.get("/health")
def health():
    return {"status": "ok", "tier": "backend"}

@app.get("/items")
def list_items():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS items (id SERIAL PRIMARY KEY, name TEXT NOT NULL);")
        cur.execute("SELECT id, name FROM items ORDER BY id;")
        rows = [{"id": r[0], "name": r[1]} for r in cur.fetchall()]
        cur.close()
        conn.close()
        return {"items": rows}
    except Exception as exc:
        return {"items": [], "db_status": "not_connected", "detail": str(exc)}
