from fastapi import APIRouter
from app.models.transacao import Saque, Deposito, Transferencia
from app.services.transacoes_service import depositar, sacar, transferir
from fastapi import HTTPException, status

router_transacoes = APIRouter(prefix="/transacoes")

@router_transacoes.post("/depositar")
def depositar_route(deposito: Deposito):
    try:
        conta_encontrada = depositar(deposito.id_conta, deposito.valor)
    except ValueError as e:
        raise HTTPException(
           status_code = status.HTTP_400_BAD_REQUEST,
            detail = str(e)
        )
    if conta_encontrada is None:
        raise HTTPException(
           status_code = status.HTTP_404_NOT_FOUND,
            detail = "Conta não encontrada"
        )
    return conta_encontrada

@router_transacoes.post("/sacar")
def sacar_route(saque: Saque):
    try:
        conta_encontrada = sacar(saque.id_conta, saque.valor)
    except ValueError as e:
        raise HTTPException(
           status_code = status.HTTP_400_BAD_REQUEST,
            detail = str(e)
        )
    if conta_encontrada is None:
        raise HTTPException(
           status_code = status.HTTP_404_NOT_FOUND,
            detail = "Conta não encontrada"
        )
    return conta_encontrada 

@router_transacoes.post("/transferir")
def transferir_route(transferencia: Transferencia):
    try:
        conta_encontrada = transferir(transferencia.id_origem, transferencia.id_destino, transferencia.valor)
    except ValueError as e:
        raise HTTPException(
           status_code = status.HTTP_400_BAD_REQUEST,
            detail = str(e)
        )
    if conta_encontrada is None:
        raise HTTPException(
           status_code = status.HTTP_404_NOT_FOUND,
            detail = "Conta não encontrada"
        )
    return conta_encontrada 