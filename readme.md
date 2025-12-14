# API de Gerenciamento de Pedidos

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.0-green?logo=fastapi)](https://fastapi.tiangolo.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.30-red?logo=python)](https://docs.sqlalchemy.org/)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-0.29.0-purple?logo=python)](https://www.uvicorn.org/)
[![Pydantic](https://img.shields.io/badge/Pydantic-2.7.1-blue?logo=python)](https://docs.pydantic.dev/)

---

## 📘 Descrição

Este projeto é uma **API REST para gerenciamento de pedidos**, desenvolvida como atividade acadêmica por **Leninn Marinho Rodrigues**.  
A API foi construída utilizando **FastAPI**, **SQLAlchemy** e **Pydantic**, seguindo uma arquitetura modular para facilitar manutenção, testes e escalabilidade.

---

## 📁 Estrutura de Pastas e Arquivos

/ (Raiz do Projeto) ├── main.py           # Arquivo principal (Controller e Rotas) ├── database.py       # Configuração do banco de dados (SQLAlchemy) ├── models.py         # Modelos ORM (Tabelas do Banco) ├── schemas.py        # Schemas Pydantic (Validação e Resposta) ├── requirements.txt  # Lista de dependências do projeto └── README.md         # Documentação do projeto


---

## 🧩 Camadas do Projeto

### **Model (`models.py`)**
Define a tabela `pedidos` e suas colunas no banco de dados.

### **Schema (`schemas.py`)**
Define os formatos de entrada e saída de dados (Pydantic).

### **Config (`database.py`)**
Configuração e conexão com o banco SQLite.

### **Controller (`main.py`)**
Gerencia as rotas, recebe requisições e aplica a lógica de execução.

---

## 📦 Pacotes Utilizados

As dependências estão listadas no arquivo `requirements.txt`, **sem especificação de versões**, para evitar conflitos com a versão do Python instalada localmente.

```txt
fastapi
uvicorn
sqlalchemy
pydantic

Essa abordagem garante maior compatibilidade com diferentes ambientes, especialmente durante testes ou execução local.

▶️ Como Rodar o Projeto
1. Instale as dependências:
pip install -r requirements.txt

2. Execute o servidor:
python -m uvicorn main:app --reload

3. Acesse a documentação automática:

• 	Swagger UI → http://127.0.0.1:8000/docs
• 	Redoc → http://127.0.0.1:8000/redoc

🧪 Testando as Rotas
Você pode testar usando Swagger UI, Postman, Insomnia ou curl.
- GET /pedidos — Lista todos os pedidos
- POST /pedidos — Cria um novo pedido
- GET /pedidos/{id} — Busca um pedido pelo ID
- PUT /pedidos/{id} — Atualiza um pedido existente
- DELETE /pedidos/{id} — Remove um pedido

🖼️ Evidências de Execução
Abaixo estão os prints comprovando o funcionamento da API na máquina local

1. GET /pedidos — Listar pedidos
![Inicio](image.png)
![Pedidos](image-1.png)


2. POST /pedidos — Criar pedido
![Criar Pedido](image-2.png)


3. GET /pedidos/{id} — Buscar por ID
![Pedidos por ID](image-3.png)


4. PUT /pedidos/{id} — Atualizar pedido
![Atualizar Pedido](image-4.png)


5. DELETE /pedidos/{id} — Remover pedido
![Pedido Deletado](image-5.png)


