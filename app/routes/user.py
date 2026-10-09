from fastapi import APIRouter

from app.config.db import connection
from app.models.user import user_table

router = APIRouter()


@router.get("/users")
async def get_users():
    return connection.execute(user_table.select()).fetchall()
