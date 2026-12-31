from fastapi import FastAPI, Body
from typing import Optional

app = FastAPI()

# BEGIN (write your solution here)
from pydantic import BaseModel


class User(BaseModel):
    username: str
    email: str
    age: Optional[int] = None


@app.post("/users")
def create_user(user: User):
    return {**user.model_dump(), "status": "User created"}
# END
