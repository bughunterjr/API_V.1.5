from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from workout_api.database import SessionLocal
from workout_api.centro_treinamento.models import CentroTreinamentoModel
from workout_api.centro_treinamento.schemas import (
    CentroTreinamentoCreate,
    CentroTreinamentoResponse
)

router = APIRouter(prefix="/centros", tags=["Centros"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=CentroTreinamentoResponse)
def criar_centro(
    centro: CentroTreinamentoCreate,
    db: Session = Depends(get_db)
):
    novo = CentroTreinamentoModel(**centro.dict())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo
