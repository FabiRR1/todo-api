from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base


class PrioridadEnum(str, enum.Enum):
    baja = "baja"
    media = "media"
    alta = "alta"


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(200), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    creado_en = Column(DateTime(timezone=True), server_default=func.now())

    listas = relationship("ListaTareas", back_populates="usuario", cascade="all, delete")


class ListaTareas(Base):
    __tablename__ = "listas_tareas"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(200), nullable=False)
    descripcion = Column(String(500), nullable=True)
    creado_en = Column(DateTime(timezone=True), server_default=func.now())

    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)

    usuario = relationship("Usuario", back_populates="listas")
    tareas = relationship("Tarea", back_populates="lista", cascade="all, delete")


class Tarea(Base):
    __tablename__ = "tareas"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(200), nullable=False)
    descripcion = Column(String(1000), nullable=True)
    completada = Column(Boolean, default=False)
    prioridad = Column(Enum(PrioridadEnum), default=PrioridadEnum.media)
    fecha_limite = Column(DateTime(timezone=True), nullable=True)
    creado_en = Column(DateTime(timezone=True), server_default=func.now())

    lista_id = Column(Integer, ForeignKey("listas_tareas.id"), nullable=False)
    lista = relationship("ListaTareas", back_populates="tareas")