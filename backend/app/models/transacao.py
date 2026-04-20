from pydantic import BaseModel

class Deposito(BaseModel):
    id_conta: str
    valor: float
class Saque(BaseModel):
    id_conta: str
    valor: float
class Transferencia(BaseModel):
    id_origem: str
    id_destino: str
    valor: float