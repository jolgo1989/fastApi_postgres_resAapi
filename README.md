# API REST de usuarios con FastAPI y PostgreSQL

API REST sencilla para gestionar usuarios, construida con FastAPI y SQLAlchemy Core, con PostgreSQL como base de datos.

## Funcionalidades

- Crear y consultar usuarios.
- Listar todos los usuarios.
- Actualizar y eliminar usuarios por su identificador.
- Validar el formato del correo electrónico con Pydantic.
- Excluir la contraseña de las respuestas de la API mediante el esquema de salida.

## Tecnologías

- Python 3.12
- FastAPI
- SQLAlchemy
- Psycopg 3
- PostgreSQL
- uv para la gestión del entorno y las dependencias

## Requisitos

- Python 3.12 o superior.
- [uv](https://docs.astral.sh/uv/).
- Una instancia de PostgreSQL.

## Instalación y configuración

1. Clona el repositorio y entra en la carpeta del proyecto.
2. Instala las dependencias:

   ```powershell
   uv sync
   ```

3. Crea en PostgreSQL una base de datos llamada `storedb` o ajusta el nombre según tu configuración.
4. Configura la URL de conexión de PostgreSQL en `app/config/db.py`. Por ejemplo:

   ```python
   engine = create_engine(
       "postgresql+psycopg://USUARIO:CONTRASEÑA@localhost:5432/storedb"
   )
   ```

   Sustituye `USUARIO` y `CONTRASEÑA` por las credenciales de tu base de datos. No publiques credenciales reales en el repositorio.

Al iniciar la aplicación, SQLAlchemy crea la tabla `users` si todavía no existe.

## Iniciar la API

Desde la raíz del proyecto, ejecuta:

```powershell
uv run uvicorn main:app --reload
```

La API estará disponible en `http://127.0.0.1:8000`. La documentación interactiva de Swagger UI se encuentra en `http://127.0.0.1:8000/docs`; también está disponible ReDoc en `http://127.0.0.1:8000/redoc`.

## Endpoints

| Método   | Ruta               | Descripción                              |
| -------- | ------------------ | ---------------------------------------- |
| `GET`    | `/users`           | Lista los usuarios.                      |
| `POST`   | `/users`           | Crea un usuario.                         |
| `GET`    | `/users/{user_id}` | Obtiene un usuario por su ID.            |
| `PUT`    | `/users/{user_id}` | Actualiza los datos de un usuario.       |
| `DELETE` | `/users/{user_id}` | Elimina un usuario y devuelve sus datos. |

Las operaciones de creación y actualización reciben un objeto con `name`, `email` y `password`. Ejemplo:

```json
{
  "name": "Ana Pérez",
  "email": "ana@example.com",
  "password": "mi-contraseña"
}
```

Las respuestas de usuario incluyen `id`, `name` y `email`; no exponen el campo `password`. Las rutas que buscan un usuario por ID responden con `404` si no existe.

## Estructura del proyecto

```text
.
├── app/
│   ├── config/db.py       # Motor y conexión a PostgreSQL
│   ├── models/user.py     # Definición de la tabla users
│   ├── routes/user.py     # Endpoints de usuarios
│   └── schemas/user.py    # Esquemas de entrada y salida
├── main.py                # Aplicación FastAPI
├── pyproject.toml         # Dependencias y configuración del proyecto
└── uv.lock                # Versiones bloqueadas de dependencias
```

## Nota sobre contraseñas

El código cifra las contraseñas con Fernet, pero genera la clave al iniciar el proceso y no la guarda en una configuración persistente. Por ello, la gestión actual de claves es apropiada solo para pruebas y debe revisarse antes de usar la API en producción. No se recomienda almacenar credenciales de PostgreSQL directamente en el código para un despliegue real.
