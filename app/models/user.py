from sqlalchemy import  Table, Column
from sqlalchemy.types import Integer, String
from app.config.db import meta , engine

user_table = Table(
    "users",
    meta,
    Column("id", Integer, primary_key=True),
    Column("name", String(255)),
    Column("email", String(255)),
    Column("password", String(255)),
)

meta.create_all(engine)  # Crea la tabla en la base de datos si no existe