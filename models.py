from sqlalchemy import Column, Integer, String, Float
from database import Base

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    cliente = Column(String, index=True)
    produto = Column(String)
    quantidade = Column(Integer)
    valor_unitario = Column(Float)
    status = Column(String, default="Pendente")