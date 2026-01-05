from typing import TYPE_CHECKING

from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from workout_api.contrib.models import BaseModel

if TYPE_CHECKING:
    from workout_api.atleta.models import AtletaModel


class CentroTreinamentoModel(BaseModel):
    __tablename__ = "centros_treinamento"

    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(50), nullable=False)
    endereco: Mapped[str] = mapped_column(String(100), nullable=False)

    atletas: Mapped[list["AtletaModel"]] = relationship(
        back_populates="centro_treinamento",
        cascade="all, delete-orphan"
    )
