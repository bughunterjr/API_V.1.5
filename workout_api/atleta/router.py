from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from workout_api.database import SessionLocal
from workout_api.atleta.models import AtletaModel
from workout_api.atleta.schemas import AtletaCreate, AtletaResponse

router = APIRouter(prefix="/atletas", tags=["Atletas"])


# Conexão com o banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# POST — criar atleta
@router.post("/", response_model=AtletaResponse)
def criar_atleta(atleta: AtletaCreate, db: Session = Depends(get_db)):
    novo_atleta = AtletaModel(**atleta.dict())
    db.add(novo_atleta)
    db.commit()
    db.refresh(novo_atleta)
    return novo_atleta


# GET — listar todos
@router.get("/", response_model=List[AtletaResponse])
def listar_atletas(db: Session = Depends(get_db)):
    return db.query(AtletaModel).all()


# GET — buscar por id
@router.get("/{id}", response_model=AtletaResponse)
def buscar_atleta(id: int, db: Session = Depends(get_db)):
    atleta = db.query(AtletaModel).filter(AtletaModel.pk_id == id).first()

    if not atleta:
        raise HTTPException(status_code=404, detail="Atleta não encontrado")

    return atleta


# PUT — atualizar
@router.put("/{id}", response_model=AtletaResponse)
def atualizar_atleta(id: int, dados: AtletaCreate, db: Session = Depends(get_db)):
    atleta = db.query(AtletaModel).filter(AtletaModel.pk_id == id).first()

    if not atleta:
        raise HTTPException(status_code=404, detail="Atleta não encontrado")

    atleta.nome = dados.nome
    atleta.cpf = dados.cpf
    atleta.peso = dados.peso
    atleta.centro_treinamento_id = dados.centro_treinamento_id

    db.commit()
    db.refresh(atleta)
    return atleta


# DELETE — apagar
@router.delete("/{id}", status_code=204)
def deletar_atleta(id: int, db: Session = Depends(get_db)):
    atleta = db.query(AtletaModel).filter(AtletaModel.pk_id == id).first()

    if not atleta:
        raise HTTPException(status_code=404, detail="Atleta não encontrado")

    db.delete(atleta)
    db.commit()
