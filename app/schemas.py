from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from app.models import PrioridadEnum


# ── USUARIOS ──────────────────────────────────────────────

class UsuarioCrear(BaseModel):
    nombre: str
    email: EmailStr
    password: str


class UsuarioRespuesta(BaseModel):
    id: int
    nombre: str
    email: str
    creado_en: datetime

    class Config:
        from_attributes = True


# ── AUTENTICACIÓN ─────────────────────────────────────────

class LoginDatos(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


# ── LISTAS DE TAREAS ──────────────────────────────────────

class ListaCrear(BaseModel):
    titulo: str
    descripcion: Optional[str] = None


class ListaActualizar(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None


class ListaRespuesta(BaseModel):
    id: int
    titulo: str
    descripcion: Optional[str]
    creado_en: datetime
    usuario_id: int

    class Config:
        from_attributes = True


# ── TAREAS ────────────────────────────────────────────────

class TareaCrear(BaseModel):
    titulo: str
    descripcion: Optional[str] = None
    prioridad: PrioridadEnum = PrioridadEnum.media
    fecha_limite: Optional[datetime] = None


class TareaActualizar(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    completada: Optional[bool] = None
    prioridad: Optional[PrioridadEnum] = None
    fecha_limite: Optional[datetime] = None


class TareaRespuesta(BaseModel):
    id: int
    titulo: str
    descripcion: Optional[str]
    completada: bool
    prioridad: PrioridadEnum
    fecha_limite: Optional[datetime]
    creado_en: datetime
    lista_id: int

    class Config:
        from_attributes = True