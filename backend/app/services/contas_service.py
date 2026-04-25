import uuid
from app.database.db import conectar
from uuid import UUID

def criar_conta(nome, saldo):
    conn = conectar()
    cursor = conn.cursor()
    id_conta = str(uuid.uuid4())

    conta = {
        "id": id_conta,
        "nome": nome,
        "saldo": saldo
    }
    
    cursor.execute( 
        "INSERT INTO contas (id, nome, saldo) VALUES (%s, %s, %s)",
        (id_conta, nome, saldo)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return conta

def buscar_conta(id_conta: UUID):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, nome, saldo FROM contas WHERE id = %s",
        (id_conta,)
    )
    encontrada = cursor.fetchone()
    cursor.close()
    conn.close()
    if encontrada:
        return{
            "id": encontrada[0],
            "nome": encontrada[1],
            "saldo": encontrada[2]
        }
    return None
def mostrar_lista_contas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT id, nome, saldo FROM contas")
    linhas = cursor.fetchall()

    contas_formatadas = []

    for linha in linhas:
        contas_formatadas.append({"id": linha[0], "nome": linha[1], "saldo": linha[2]})

    cursor.close()
    conn.close()

    return contas_formatadas