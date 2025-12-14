from pydantic import BaseModel

class PedidoBase(BaseModel):
    cliente: str
    produto: str
    quantidade: int
    valor_unitario: float
    status: str = "Pendente"

class PedidoCreate(PedidoBase):
    pass

class PedidoResponse(PedidoBase):
    id: int

    class Config:
        from_attributes = True