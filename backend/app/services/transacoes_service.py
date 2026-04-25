from app.services.contas_service import buscar_conta
from app.database.db import conectar
from uuid import UUID
def depositar(id_conta: UUID, valor):
    conn = conectar()
    cursor = conn.cursor()

    conta = buscar_conta(id_conta)
    if conta is None:
        return None
    if valor <= 0:
        raise ValueError ("Valor inválido")

    cursor.execute(
        "UPDATE contas SET saldo = saldo + %s WHERE id = %s",
        (valor, id_conta)
    )
    conn.commit()

    cursor.execute(
        "SELECT id, nome, saldo FROM contas WHERE id = %s",
        (id_conta,)
    )
    conta_atualizada = cursor.fetchone()
    cursor.close()
    conn.close()

    if not conta_atualizada:
        return None
    return{
        "id": conta_atualizada[0],
        "nome": conta_atualizada[1],
        "saldo": conta_atualizada[2]
    }

def sacar(id_conta: UUID, valor):
    conn = conectar()
    cursor = conn.cursor()

    conta = buscar_conta(id_conta)
    if conta is None:
        return None
    if valor <= 0:
        raise ValueError ("Valor inválido")
    if valor > conta["saldo"]:
        raise ValueError ("Saldo insuficiente")
    
    cursor.execute(
        "UPDATE contas SET saldo = saldo - %s WHERE id = %s",
        (valor, id_conta)
    )
    conn.commit()

    cursor.execute(
        "SELECT id, nome, saldo FROM contas WHERE id = %s",
        (id_conta,)
    )
    conta_atualizada = cursor.fetchone()

    cursor.close()
    conn.close()

    if not conta_atualizada:
        return None
    return{
        "id": conta_atualizada[0],
        "nome": conta_atualizada[1],
        "saldo": conta_atualizada[2]
    }

def transferir(id_origem: UUID, id_destino: UUID, valor):
    conn = conectar()
    cursor = conn.cursor()

    remetente = buscar_conta(id_origem)
    destinatario = buscar_conta(id_destino)

    if remetente is None or destinatario is None:
        return None
    if id_origem == id_destino:
        raise ValueError ("Impossível transferir para si mesmo")
    if valor <= 0:
        raise ValueError ("Valor inválido")
    if valor > remetente["saldo"]:
        raise ValueError ("Saldo insuficiente")

    remetente_atualizado = None
    destinatario_atualizado = None

    try:
        cursor.execute(
            "UPDATE contas SET saldo = saldo - %s WHERE id = %s",
            (valor, id_origem)
        )
        cursor.execute(
            "UPDATE contas SET saldo = saldo + %s WHERE id = %s",
            (valor, id_destino)
        )
        conn.commit()

        cursor.execute(
            "SELECT id, nome, saldo FROM contas WHERE id = %s",
            (id_origem,)
        )
        remetente_atualizado = cursor.fetchone()

        cursor.execute(
            "SELECT id, nome, saldo FROM contas WHERE id = %s",
            (id_destino,)
        )
        destinatario_atualizado = cursor.fetchone()

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()

    if not destinatario_atualizado or not remetente_atualizado:
        return None
    return{
        "remetente": {
            "id": remetente_atualizado[0],
            "nome": remetente_atualizado[1],
            "saldo": remetente_atualizado[2]
        },
        "destinatario": {
            "id": destinatario_atualizado[0],
            "nome": destinatario_atualizado[1],
            "saldo": destinatario_atualizado[2]
        }
    }