from fastapi import FastAPI
import psycopg2
import redis
import json
import time

app = FastAPI()

conn = None
r = None

# ---------- DB CONNECTION ----------
def connect_db():
    global conn
    for i in range(10):
        try:
            conn = psycopg2.connect(
                dbname="appdb",
                user="postgres",
                password="postgres123",
                host="db",
                port=5432
            )
            print("✅ Connected to PostgreSQL")
            return
        except Exception as e:
            print(f"⏳ DB not ready, retrying... ({i})")
            time.sleep(2)
    raise Exception("❌ Could not connect to DB")


# ---------- REDIS CONNECTION ----------
def connect_redis():
    global r
    for i in range(10):
        try:
            r = redis.Redis(
                host="redis",
                port=6379,
                decode_responses=True
            )
            r.ping()
            print("✅ Connected to Redis")
            return
        except Exception:
            print(f"⏳ Redis not ready, retrying... ({i})")
            time.sleep(2)
    raise Exception("❌ Could not connect to Redis")


# ---------- CREATE TABLE ----------
def init_db():
    with conn.cursor() as cur:
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name TEXT
        );
        """)
        conn.commit()


# ---------- STARTUP EVENT ----------
@app.on_event("startup")
def startup():
    connect_db()
    connect_redis()
    init_db()


# ---------- API ----------
@app.get("/users")
def get_users():

    cached = r.get("users")

    if cached:
        return {"source": "cache", "users": json.loads(cached)}

    with conn.cursor() as cur:
        cur.execute("SELECT * FROM users")
        rows = cur.fetchall()

    users = [{"id": row[0], "name": row[1]} for row in rows]

    r.set("users", json.dumps(users), ex=60)

    return {"source": "database", "users": users}