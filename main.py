from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
app = FastAPI()
users = {
    1:{
        "name": "benjamin okojie",
        "age": 24,
        "website":"benokojie.com",
        "degree": "computerscience"
    },
}
class Users(BaseModel):
    name:str
    age:int
    website:str
    degree:str

@app.get("/")
def root():
    return "this is the root url"
@app.get("/users/{user_id}")
def getusers(user_id:int):
    if user_id in users:
        return users[user_id]
    else:
        raise HTTPException(status_code=404, detail="no user with that id exists")
@app.post("/createusers")
def createusers(user:Users):
    users.update({len(users)+1:user})
    return{"item created"}
@app.delete("/deleteusers/{user_id}")
def deleteusers(user_id:int):
    users.pop(user_id)
    return{"item removed"}
