from fastapi import FastAPI

from workout_api.database import engine, Base
from workout_api.atleta.router import router as atleta_router
from workout_api.centro_treinamento.router import router as centro_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="workout_api")

app.include_router(atleta_router)
app.include_router(centro_router)
