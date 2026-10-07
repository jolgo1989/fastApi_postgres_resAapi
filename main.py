from fastapi import FastAPI
from app.routes.user import get_users, router as user

app = FastAPI()
app.include_router(user)
