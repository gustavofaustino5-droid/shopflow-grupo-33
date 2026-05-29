from pydantic import BaseModel

class Pagamento(BaseModel):
    id: int
    status: str
    