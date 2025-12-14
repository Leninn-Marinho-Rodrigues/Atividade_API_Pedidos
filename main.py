from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import models, schemas, database

database.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="API de Gestão de Pedidos")

@app.get("/pedidos/", response_model=List[schemas.PedidoResponse], tags=["Pedidos"])
def listar_pedidos(db: Session = Depends(database.get_db)):
    return db.query(models.Pedido).all()

@app.post("/pedidos/", response_model=schemas.PedidoResponse, status_code=status.HTTP_201_CREATED, tags=["Pedidos"])
def criar_pedido(pedido: schemas.PedidoCreate, db: Session = Depends(database.get_db)):
    novo_pedido = models.Pedido(**pedido.dict())
    db.add(novo_pedido)
    db.commit()
    db.refresh(novo_pedido)
    return novo_pedido

@app.get("/pedidos/{pedido_id}", response_model=schemas.PedidoResponse, tags=["Pedidos"])
def obter_pedido(pedido_id: int, db: Session = Depends(database.get_db)):
    pedido = db.query(models.Pedido).filter(models.Pedido.id == pedido_id).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    return pedido

@app.put("/pedidos/{pedido_id}", response_model=schemas.PedidoResponse, tags=["Pedidos"])
def atualizar_pedido(pedido_id: int, pedido_atualizado: schemas.PedidoCreate, db: Session = Depends(database.get_db)):
    pedido_db = db.query(models.Pedido).filter(models.Pedido.id == pedido_id).first()
    if not pedido_db:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    
    pedido_db.cliente = pedido_atualizado.cliente
    pedido_db.produto = pedido_atualizado.produto
    pedido_db.quantidade = pedido_atualizado.quantidade
    pedido_db.valor_unitario = pedido_atualizado.valor_unitario
    pedido_db.status = pedido_atualizado.status
    
    db.commit()
    db.refresh(pedido_db)
    return pedido_db

@app.delete("/pedidos/{pedido_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Pedidos"])
def deletar_pedido(pedido_id: int, db: Session = Depends(database.get_db)):
    pedido_db = db.query(models.Pedido).filter(models.Pedido.id == pedido_id).first()
    if not pedido_db:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    db.delete(pedido_db)
    db.commit()
    return None