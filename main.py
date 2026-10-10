from fastapi import FastAPI

from app.routes.user import router as user_router


app = FastAPI(

 #esta información se mostrará en la documentación automática de la API (http://127.0.0.1:8000/docs#/)
    openapi_tags = [
        {
            "name": "users",
            "description": "Operaciones relacionadas con usuarios."
        }
    ],
    title="API REST con FastAPI y PostgreSQL",
    description="API REST para gestionar usuarios, con FastAPI y PostgreSQL.",
    version="1.0.0",


)
app.include_router(user_router)
