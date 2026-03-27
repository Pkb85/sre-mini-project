from fastapi import FastAPI
import psycopg2

app = FastAPI()

# Database connection
conn = psycopg2.connect(
    dbname="appdb",
    user="postgres",
    password="postgres123",
    host="localhost"
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/add-user")
def add_user(name: str):
    cur = conn.cursor()
    cur.execute("INSERT INTO users (name) VALUES (%s)", (name,))
    conn.commit()
    cur.close()

    return {"message": "User added"}

@app.get("/users")
def get_users():
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()
    cur.close()

    users = [{"id": r[0], "name": r[1]} for r in rows]

    return {"users": users}
