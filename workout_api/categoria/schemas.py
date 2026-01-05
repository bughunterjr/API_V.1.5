from pydantic import BaseModel


class CategoriaCreate(BaseModel):
    nome: str


class CategoriaResponse(CategoriaCreate):
    pk_id: int

    class Config:
        from_attributes = True
