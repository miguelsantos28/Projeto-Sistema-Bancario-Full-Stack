const form = document.getElementById("form_criar_conta");

form.addEventListener("submit", function(evento) {
    evento.preventDefault();

    const nome = document.getElementById("nome").value;
    const saldo = document.getElementById("saldo").value;
    const resultadoCriar = document.getElementById("resultado");

    const url = "http://127.0.0.1:8000/contas";
    const dados = {
        nome: nome,
        saldo: parseFloat(saldo)
    };

    const dadosJSON = JSON.stringify(dados);

    fetch(url, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: dadosJSON
    })
    .then(resposta => {
        return resposta.json();
    })
    .then(dados => {
        console.log(dados);

        resultadoCriar.innerHTML = `
            Conta criada com sucesso!<br>
            Nome: ${dados.nome}<br>
            Saldo: ${dados.saldo}
        `;
        document.getElementById("nome").value = "";
        document.getElementById("saldo").value = "";
    });
});

const formBuscar = document.getElementById("form_buscar_conta");

formBuscar.addEventListener("submit", function(evento) {
    evento.preventDefault();

    const id = document.getElementById("id").value;
    const resultadoBuscar = document.getElementById("resultado_buscar");
    const url = `http://127.0.0.1:8000/contas/${id}`;
    
    if (!id) {
    resultadoBuscar.innerHTML = `<span class="erro">Informe um ID válido</span>`;
    return;
}
    fetch(url)
        .then(resposta => {
    return resposta.json().then(dados => {
        return {
            ok: resposta.ok,
            dados: dados
        };
    });
})
    .then(resultado => {
    if (!resultado.ok) {
        resultadoBuscar.innerHTML = `<span class = "erro">Erro: ${resultado.dados.detail}</span>`;
    } else {
        resultadoBuscar.innerHTML = ` <span class="sucesso">
            Conta encontrada com sucesso!<br>
            ID: ${resultado.dados.id}<br>
            Nome: ${resultado.dados.nome}<br>
            Saldo: ${resultado.dados.saldo} </span>
        `;
    }
    document.getElementById("id").value = "";
    })
    .catch(erro => {
    resultadoBuscar.innerHTML = `<span class="erro">Erro inesperado</span>`;
    console.error(erro);
});
})
const botaoListar = document.getElementById("listar");

botaoListar.addEventListener("click", function(evento) {

    const resultadoListar = document.getElementById("resultado_listar");
    const url = `http://127.0.0.1:8000/contas`;

    fetch(url)
        .then(resposta => resposta.json())
        .then(dados => {
            let conteudo = "";
            dados.forEach(function(conta){
                conteudo += `
                <div>
                    ID: ${conta.id}<br>
                    Nome: ${conta.nome}<br>
                    Saldo: ${conta.saldo}
                </div>
                `;
            });
            resultadoListar.innerHTML = conteudo;
            ;
        });
});
const formDepositar = document.getElementById("form_depositar");

formDepositar.addEventListener("submit", function(evento) {
    evento.preventDefault();

    const id_conta = document.getElementById("id_depositar").value;
    const valor = document.getElementById("valor").value;
    const resultadoDepositar = document.getElementById("resultado_depositar");

    const url = "http://127.0.0.1:8000/transacoes/depositar";
    if (!id_conta) {
    resultadoDepositar.innerHTML = `<span class="erro">Informe um ID válido</span>`;
    return;
}
    const dados = {
        id_conta: id_conta,
        valor: parseFloat(valor)
    };

    const dadosJSON = JSON.stringify(dados);
    fetch(url, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: dadosJSON
    })
    .then(resposta => {
    return resposta.json().then(dados => {
        return {
            ok: resposta.ok,
            dados: dados
        };
    });
})
    .then(resultado => {
    if (!resultado.ok) {
        resultadoDepositar.innerHTML = `<span class = "erro">Erro: ${resultado.dados.detail}</span>`;
    } else {
        resultadoDepositar.innerHTML = ` <span class="sucesso">
            Depósito realizado com sucesso!<br>
            ID: ${resultado.dados.id}<br>
            Saldo: ${resultado.dados.saldo} </span>
        `;
    }
    document.getElementById("id_depositar").value = "";
    document.getElementById("valor").value = "";
    })
    .catch(erro => {
    resultadoDepositar.innerHTML = `<span class="erro">Erro inesperado</span>`;
    console.error(erro);
});
})
const formSacar = document.getElementById("form_sacar");

formSacar.addEventListener("submit", function(evento) {
    evento.preventDefault();

    const id_conta = document.getElementById("id_sacar").value;
    const valor = document.getElementById("valor_sacar").value;
    const resultadoSacar = document.getElementById("resultado_sacar");

    const url = "http://127.0.0.1:8000/transacoes/sacar";
    
    if (!id_conta) {
        resultadoSacar.innerHTML = `<span class="erro">Informe um ID válido</span>`;
        return;
    }
    const dados = {
        id_conta: id_conta,
        valor: parseFloat(valor)
    };
    const dadosJSON = JSON.stringify(dados);

    fetch(url, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: dadosJSON
    })
    .then(resposta => {
    return resposta.json().then(dados => {
        return {
            ok: resposta.ok,
            dados: dados
        };
    });
})
    .then(resultado => {
    if (!resultado.ok) {
        resultadoSacar.innerHTML = `<span class = "erro">Erro: ${resultado.dados.detail}</span>`;
    } else {
        resultadoSacar.innerHTML = ` <span class = "sucesso">
            Saque realizado com sucesso!<br>
            ID: ${resultado.dados.id}<br>
            Saldo: ${resultado.dados.saldo}
        </span>`;
    }
    document.getElementById("id_sacar").value = "";
    document.getElementById("valor_sacar").value = "";
    })
    .catch(erro => {
        resultadoSacar.innerHTML = `<span class="erro">Erro inesperado</span>`;
        console.error(erro);
    });
})
const formTransferir = document.getElementById("form_transferir");

formTransferir.addEventListener("submit", function(evento) {
    evento.preventDefault();

    const id_origem = document.getElementById("id_origem").value;
    const id_destino = document.getElementById("id_destino").value;
    const valor = document.getElementById("valor_transferir").value;
    const resultadoTransferir = document.getElementById("resultado_transferir");

    const url = "http://127.0.0.1:8000/transacoes/transferir";
    if (!id_origem || !id_destino) {
    resultadoTransferir.innerHTML = `<span class="erro">Informe um ID válido</span>`;
    return;
}
    const dados = {
        id_origem: id_origem,
        id_destino: id_destino,
        valor: parseFloat(valor)
    };

    const dadosJSON = JSON.stringify(dados);
    fetch(url, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: dadosJSON
    })
    .then(resposta => {
    return resposta.json().then(dados => {
        return {
            ok: resposta.ok,
            dados: dados
        };
    });
})
    .then(resultado => {
    if (!resultado.ok) {
        resultadoTransferir.innerHTML = `<span class = "erro">Erro: ${resultado.dados.detail}</span>`;
    } else {
        resultadoTransferir.innerHTML = ` <span class = "sucesso">
        Transferência realizada com sucesso!<br><br>

        <strong>Remetente:</strong><br>
        Nome: ${resultado.dados.remetente.nome}<br>
        Saldo: ${resultado.dados.remetente.saldo}<br>
        ID: ${resultado.dados.remetente.id}<br><br>

        <strong>Destinatário:</strong><br>
        Nome: ${resultado.dados.destinatario.nome}<br>
        Saldo: ${resultado.dados.destinatario.saldo}<br>
        ID: ${resultado.dados.destinatario.id}
    </span>`;
    }
    document.getElementById("id_origem").value = "";
    document.getElementById("id_destino").value = "";
    document.getElementById("valor_transferir").value = "";
    })
    .catch(erro => {
    resultadoTransferir.innerHTML = `<span class="erro">Erro inesperado</span>`;
    console.error(erro);
});
})
