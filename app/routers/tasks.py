from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app import models, schemas, auth

router = APIRouter(prefix="/listas/{lista_id}/tareas", tags=["Tareas"])


def verificar_lista(lista_id: int, usuario_actual: models.Usuario, db: Session):
    lista = db.query(models.ListaTareas).filter(
        models.ListaTareas.id == lista_id,
        models.ListaTareas.usuario_id == usuario_actual.id
    ).first()
    if not lista:
        raise HTTPException(status_code=404, detail="Lista no encontrada")
    return lista


@router.post("/", response_model=schemas.TareaRespuesta, status_code=201)
def crear_tarea(
    lista_id: int,
    datos: schemas.TareaCrear,
    db: Session = Depends(get_db),
    usuario_actual: models.Usuario = Depends(auth.obtener_usuario_actual)
):
    verificar_lista(lista_id, usuario_actual, db)
    nueva_tarea = models.Tarea(**datos.model_dump(), lista_id=lista_id)
    db.add(nueva_tarea)
    db.commit()
    db.refresh(nueva_tarea)
    return nueva_tarea


@router.get("/", response_model=List[schemas.TareaRespuesta])
def obtener_tareas(
    lista_id: int,
    completada: Optional[bool] = Query(None, description="Filtrar por estado: true o false"),
    prioridad: Optional[models.PrioridadEnum] = Query(None, description="Filtrar por prioridad"),
    db: Session = Depends(get_db),
    usuario_actual: models.Usuario = Depends(auth.obtener_usuario_actual)
):
    verificar_lista(lista_id, usuario_actual, db)

    query = db.query(models.Tarea).filter(models.Tarea.lista_id == lista_id)

    if completada is not None:
        query = query.filter(models.Tarea.completada == completada)
    if prioridad is not None:
        query = query.filter(models.Tarea.prioridad == prioridad)

    return query.all()


@router.patch("/{tarea_id}", response_model=schemas.TareaRespuesta)
def actualizar_tarea(
    lista_id: int,
    tarea_id: int,
    datos: schemas.TareaActualizar,
    db: Session = Depends(get_db),
    usuario_actual: models.Usuario = Depends(auth.obtener_usuario_actual)
):
    verificar_lista(lista_id, usuario_actual, db)

    tarea = db.query(models.Tarea).filter(
        models.Tarea.id == tarea_id,
        models.Tarea.lista_id == lista_id
    ).first()

    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    for campo, valor in datos.model_dump(exclude_unset=True).items():
        setattr(tarea, campo, valor)

    db.commit()
    db.refresh(tarea)
    return tarea


@router.delete("/{tarea_id}", status_code=204)
def eliminar_tarea(
    lista_id: int,
    tarea_id: int,
    db: Session = Depends(get_db),
    usuario_actual: models.Usuario = Depends(auth.obtener_usuario_actual)
):
    verificar_lista(lista_id, usuario_actual, db)

    tarea = db.query(models.Tarea).filter(
        models.Tarea.id == tarea_id,
        models.Tarea.lista_id == lista_id
    ).first()

    if not tarea:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    db.delete(tarea)
    db.commit()