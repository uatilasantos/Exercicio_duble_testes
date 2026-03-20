from app import ProcessadorDeAcoes
from unittest.mock import call


def test_executar_processo_ordem_das_chamadas(mocker):
    dados = {"nome": "João Kleber", "idade": 25}

    processador = ProcessadorDeAcoes()

    mock_validar = mocker.patch.object(processador, "validar_dados", return_value=True)
    mock_salvar = mocker.patch.object(processador, "salvar_dados", return_value=True)


    resultado = processador.executar_processo(dados)


    roteiro_esperado = [
        call(dados), 
        call(dados)  
    ]

    mock_validar.assert_called_once_with(dados)
    mock_salvar.assert_called_once_with(dados)

    assert resultado == "Processo executado com sucesso"