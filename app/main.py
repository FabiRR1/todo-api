from fastapi import FastAPI
from fastapi.security import HTTPBearer
from app.database import engine, Base
from app.routers import users, lists, tasks

Base.metadata.create_all(bind=engine)

security = HTTPBearer()

app = FastAPI(
    title="API de Gestión de Tareas",
    description="""
    API REST completa para gestionar tareas personales con autenticación JWT.
    
    ## Flujo de uso:
    1. **Regístrate** en `/usuarios/registro`
    2. **Inicia sesión** en `/usuarios/login` para obtener tu token
    3. **Usa el token** en el botón Authorize (arriba a la derecha)
    4. **Crea listas** y **agrega tareas** a cada lista
    """,
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(lists.router)
app.include_router(tasks.router)


@app.get("/", tags=["Estado"])
def raiz():
    return {"status": "ok", "mensaje": "API de Tareas funcionando correctamente"}