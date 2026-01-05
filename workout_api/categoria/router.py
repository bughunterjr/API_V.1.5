from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from workout_api.database import SessionLocal
from workout_api.categoria.models import CategoriaModel
from workout_api.categoria.schemas import CategoriaCreate, CategoriaResponse

router = APIRouter(prefix="/categorias", tags=["Categorias"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=CategoriaResponse)
def criar_categoria(categoria: CategoriaCreate, db: Session = Depends(get_db)):
    nova = CategoriaModel(**categoria.dict())
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova


@router.get("/", response_model=List[CategoriaResponse])
def listar_categorias(db: Session = Depends(get_db)):
    return db.query(CategoriaModel).all()


@router.get("/{id}", response_model=CategoriaResponse)
def buscar_categoria(id: int, db: Session = Depends(get_db)):
    categoria = db.query(CategoriaModel).filter(
        CategoriaModel.pk_id == id
    ).first()

    if not categoria:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")

    return categoria


@router.delete("/{id}", status_code=204)
def deletar_categoria(id: int, db: Session = Depends(get_db)):
    categoria = db.query(CategoriaModel).filter(
        CategoriaModel.pk_id == id
    ).first()

    if not categoria:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")

    db.delete(categoria)
    db.commit()
