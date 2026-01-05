from pydantic import BaseModel


class AtletaCreate(BaseModel):
    nome: str
    cpf: str
    peso: float
    centro_treinamento_id: int


class AtletaResponse(AtletaCreate):
    pk_id: int

    class Config:
        from_attributes = True
