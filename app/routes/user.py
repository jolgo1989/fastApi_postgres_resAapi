from fastapi import APIRouter, HTTPException
from requests import get

from app.config.db import connection
from app.models.user import user_table
from app.schemas.user import UserBase, UserOut
from cryptography.fernet import Fernet


key = Fernet.generate_key()
f = Fernet(key)

router = APIRouter()

# los tags se utilizan para organizar los endpoints en la documentación automática de la API
@router.get("/users", response_model=list[UserOut] , tags=["users"])
async def get_users():
    return connection.execute(user_table.select()).fetchall()


@router.post("/users",  response_model=UserOut, tags=["users"])
def create_user(user: UserBase):
    new_user = {
        "name": user.name,
        "email": user.email,
        "password": f.encrypt(user.password.encode()).decode(),
    }
    result = connection.execute(
        user_table.insert()
        .values(new_user)
        .returning(user_table.c.id, user_table.c.name, user_table.c.email)
    )
    connection.commit()
    return result.mappings().first()


@router.get("/users/{user_id}",  response_model=UserOut , tags=["users"])
def get_user(user_id: int):
    user = (
        connection.execute(user_table.select().where(user_table.c.id == user_id))
        .mappings()
        .first()
    )
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/users/{user_id}", response_model=UserOut , tags=["users"])
def delete_user(user_id: int):
    user = (
        connection.execute(user_table.select().where(user_table.c.id == user_id))
        .mappings()
        .first()
    )
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    connection.execute(user_table.delete().where(user_table.c.id == user_id))
    connection.commit()
    return user

@router.put("/users/{user_id}", response_model=UserOut , tags=["users"])
def update_user(user_id: int, user: UserBase):
    existing_user = (
        connection.execute(user_table.select().where(user_table.c.id == user_id))
        .mappings()
        .first()
    )
    if existing_user is None:
        raise HTTPException(status_code=404, detail="User not found")

    updated_user = {
        "name": user.name,
        "email": user.email,
        "password": f.encrypt(user.password.encode()).decode(),
    }
    connection.execute(
        user_table.update()
        .where(user_table.c.id == user_id)
        .values(updated_user)
    )
    connection.commit()

    return {**existing_user, **updated_user}    