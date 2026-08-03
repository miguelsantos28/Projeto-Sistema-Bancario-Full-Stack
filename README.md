# Sistema Bancário

Projeto criado para entender na prática os desafios de manter consistência de dados em operações financeiras: uma transferência, por exemplo, precisa debitar de uma conta e creditar em outra de forma atômica — se uma das duas partes falhar, a outra não pode acontecer. O sistema cobre criação de conta, depósito, saque e transferência entre contas, com um frontend simples consumindo a API para testar o fluxo completo.

Projeto de um sistema bancário simples com integração entre frontend e backend.

## Tecnologias

- Python (FastAPI)
- PostgreSQL
- HTML
- CSS
- JavaScript

## Funcionalidades

- Criar conta
- Buscar conta por ID
- Listar contas
- Depositar
- Sacar
- Transferir

## Como executar

1. Clone o repositório:
https://github.com/miguelsantos28/Projeto-Sistema-Bancario-Full-Stack

2. Crie e ative o ambiente virtual:
python -m venv venv
venv\Scripts\activate

3. Instale as dependências:
pip install -r requirements.txt

4. Execute o backend:
uvicorn app.main:app --reload


5. Abra o arquivo `index.html` no navegador.

## Observações

É necessário ter um banco PostgreSQL configurado corretamente para o funcionamento da aplicação.
