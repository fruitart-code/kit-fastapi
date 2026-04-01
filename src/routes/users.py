from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/api/v1")


class User(BaseModel):
    id: int
    name: str
    email: str


# In-memory store (replace with DB in real project)
_users: list[User] = []


@router.get("/users", response_model=list[User])
def list_users():
    return _users


@router.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    for u in _users:
        if u.id == user_id:
            return u
    raise HTTPException(status_code=404, detail="User not found")


@router.post("/users", response_model=User, status_code=201)
def create_user(user: User):
    _users.append(user)
    return user
