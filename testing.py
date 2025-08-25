from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Fake database
user_db = {
    1: {"name": "Alice", "age": 30},
    2: {"name": "Bob", "age": 25},
    3: {"name": "Charlie", "age": 35},  
}

# Schema for creating/updating users
class User(BaseModel):
    name: str
    age: int


# GET - All users
@app.get("/users")
def get_users():
    return user_db


# GET - Single user by ID
@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id in user_db:
        return user_db[user_id]
    raise HTTPException(status_code=404, detail="User not found")


# POST - Create new user
@app.post("/users", status_code=201)
def create_user(user: User):
    new_id = max(user_db.keys()) + 1 if user_db else 1
    user_db[new_id] = user.dict()
    return {"id": new_id, "user": user_db[new_id]}


# PUT - Update existing user (full update)
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        return {"message": "User updated", "user": user_db[user_id]}
    raise HTTPException(status_code=404, detail="User not found")


# DELETE - Remove user
@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if user_id in user_db:
        del user_db[user_id]
        return
    raise HTTPException(status_code=404, detail="User not found")
