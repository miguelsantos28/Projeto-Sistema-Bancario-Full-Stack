from fastapi import FastAPI
from app.routes.contas_route import router_contas
from app.routes.transacoes_route import router_transacoes
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router_contas)
app.include_router(router_transacoes)