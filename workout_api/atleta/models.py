from typing import TYPE_CHECKING

from sqlalchemy import Integer, String, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from workout_api.contrib.models import BaseModel

if TYPE_CHECKING:
    from workout_api.centro_treinamento.models import CentroTreinamentoModel
    from workout_api.categoria.models import CategoriaModel


class AtletaModel(BaseModel):
    __tablename__ = "atletas"

    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(50), nullable=False)
    cpf: Mapped[str] = mapped_column(String(11), nullable=False, unique=True)
    peso: Mapped[float] = mapped_column(Float, nullable=False)

    centro_treinamento_id: Mapped[int] = mapped_column(
        ForeignKey("centros_treinamento.pk_id"),
        nullable=False
    )

    centro_treinamento: Mapped["CentroTreinamentoModel"] = relationship(
        back_populates="atletas"
    )

    categoria_id: Mapped[int] = mapped_column(
        ForeignKey("categorias.pk_id"),
        nullable=False
    )

    categoria: Mapped["CategoriaModel"] = relationship(
        back_populates="atletas"
    )
