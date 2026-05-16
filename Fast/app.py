
'''from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return{
        "message":"Hello FastAPI"
    } '''

# Request Handling -POST
from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class user(BaseModel):
    name: str
    age: int

@app.post("/user")
def create_user(user: user):
    return {
        "message": "User created successfully",
        "data":user
    }

# Asynchronous
from fastapi import FastAPI
from asyncio

app=FastAPI()

@app.get("/")
async def home():
    await asyncio.sleep(5)  # request doesn't block entire server & other users can continue using app
    return {"message": "Hello"}
