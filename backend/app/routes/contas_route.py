from fastapi import APIRouter
from app.services.contas_service import criar_conta
from app.services.contas_service import buscar_conta
from app.services.contas_service import mostrar_lista_contas
from app.models.conta import Conta
from fastapi import HTTPException, status

router_contas = APIRouter()

@router_contas.post("/contas", status_code = status.HTTP_201_CREATED)
def criar_conta_route(conta: Conta):
    return criar_conta(conta.nome, conta.saldo)

@router_contas.get("/contas/{id_conta}", status_code = status.HTTP_200_OK)
def buscar_conta_route(id_conta: str):
    encontrada = buscar_conta(id_conta)
    if not encontrada:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Conta não encontrada"
        )
    return encontrada
@router_contas.get("/contas", status_code = status.HTTP_200_OK)
def mostrar_lista_contas_route():
    return mostrar_lista_contas()