from pydantic import BaseModel

class Conta(BaseModel):
    nome: str
    saldo: float