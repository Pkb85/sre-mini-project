from fastapi import FastAPI

app = FastAPI()
users = []
@app.get("/health")
def health():
    return{"status":"ok"}

@app.get("/users")
def get_users():
    return{"users":users}

@app.post("/add-user")
def add_user(name: str):
    users.append(name)
    return{"message":"User added","users":users}
