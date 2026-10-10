from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    """
    Modelo de ENTRADA: lo que la API recibe al crear un usuario (POST /users).

    - name:     nombre del usuario.
    - email:    EmailStr valida que tenga formato de correo (requiere: uv add "pydantic[email]").
    - password: contraseña en texto plano; se cifra antes de guardarla en la base de datos.

    No incluye 'id' porque lo genera automáticamente la base de datos.
    """

    name: str
    email: EmailStr
    password: str


class UserOut(BaseModel):
    """
    Modelo de SALIDA: lo que la API devuelve al cliente.
    Se usa con response_model=UserOut en los endpoints.

    Actúa como filtro: FastAPI descarta cualquier otro campo (como 'password'),
    aunque la consulta a la base de datos lo haya traído.

    - id:    identificador generado por la base de datos.
    - name:  nombre del usuario.
    - email: correo del usuario.
    """

    id: int
    name: str
    email: EmailStr
