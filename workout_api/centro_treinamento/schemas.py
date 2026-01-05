from pydantic import BaseModel


class CentroTreinamentoCreate(BaseModel):
    nome: str
    endereco: str


class CentroTreinamentoResponse(CentroTreinamentoCreate):
    pk_id: int

    class Config:
        from_attributes = True
