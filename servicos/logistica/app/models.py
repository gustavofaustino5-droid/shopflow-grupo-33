from pydantic import BaseModel

class Logistica(BaseModel):
    id: int
    status: str
    