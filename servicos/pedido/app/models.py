from pydantic import BaseModel

class Pedido(BaseModel):

    id: int
    cliente: str
    valor: float
    