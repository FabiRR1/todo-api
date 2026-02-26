from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas, auth

router = APIRouter(prefix="/listas", tags=["Listas de Tareas"])


@router.post("/", response_model=schemas.ListaRespuesta, status_code=201)
def crear_lista(
    datos: schemas.ListaCrear,
    db: Session = Depends(get_db),
    usuario_actual: models.Usuario = Depends(auth.obtener_usuario_actual)
):
    nueva_lista = models.ListaTareas(
        **datos.model_dump(),
        usuario_id=usuario_actual.id
    )
    db.add(nueva_lista)
    db.commit()
    db.refresh(nueva_lista)
    return nueva_lista


@router.get("/", response_model=List[schemas.ListaRespuesta])
def obtener_mis_listas(
    db: Session = Depends(get_db),
    usuario_actual: models.Usuario = Depends(auth.obtener_usuario_actual)
):
    return db.query(models.ListaTareas).filter(
        models.ListaTareas.usuario_id == usuario_actual.id
    ).all()


@router.get("/{lista_id}", response_model=schemas.ListaRespuesta)
def obtener_lista(
    lista_id: int,
    db: Session = Depends(get_db),
    usuario_actual: models.Usuario = Depends(auth.obtener_usuario_actual)
):
    lista = db.query(models.ListaTareas).filter(
        models.ListaTareas.id == lista_id,
        models.ListaTareas.usuario_id == usuario_actual.id
    ).first()

    if not lista:
        raise HTTPException(status_code=404, detail="Lista no encontrada")
    return lista


@router.put("/{lista_id}", response_model=schemas.ListaRespuesta)
def actualizar_lista(
    lista_id: int,
    datos: schemas.ListaActualizar,
    db: Session = Depends(get_db),
    usuario_actual: models.Usuario = Depends(auth.obtener_usuario_actual)
):
    lista = db.query(models.ListaTareas).filter(
        models.ListaTareas.id == lista_id,
        models.ListaTareas.usuario_id == usuario_actual.id
    ).first()

    if not lista:
        raise HTTPException(status_code=404, detail="Lista no encontrada")

    for campo, valor in datos.model_dump(exclude_unset=True).items():
        setattr(lista, campo, valor)

    db.commit()
    db.refresh(lista)
    return lista


@router.delete("/{lista_id}", status_code=204)
def eliminar_lista(
    lista_id: int,
    db: Session = Depends(get_db),
    usuario_actual: models.Usuario = Depends(auth.obtener_usuario_actual)
):
    lista = db.query(models.ListaTareas).filter(
        models.ListaTareas.id == lista_id,
        models.ListaTareas.usuario_id == usuario_actual.id
    ).first()

    if not lista:
        raise HTTPException(status_code=404, detail="Lista no encontrada")

    db.delete(lista)
    db.commit()