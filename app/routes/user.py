from fastapi import APIRouter

from app.config.db import connection
from app.models.user import user_table
from app.schemas.user import UserBase
from cryptography.fernet import Fernet

key = Fernet.generate_key()
f = Fernet(key)

router = APIRouter()


@router.get("/users")
async def get_users():
    return connection.execute(user_table.select()).fetchall()

@router.post("/users")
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
