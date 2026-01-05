from workout_api.database import Base


class BaseModel(Base):
    __abstract__ = True
