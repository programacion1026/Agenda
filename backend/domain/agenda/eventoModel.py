from pydantic import BaseModel
from datetime import datetime

class EventoModel(BaseModel):
    id: int | None = None
    titulo: str
    descripcion: str
    fecha: datetime
    usuario_id: int