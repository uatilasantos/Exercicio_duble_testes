from app import processar_envio


def test_processar_envio_chama_funcao_externa(mocker):

    mock_enviar = mocker.patch("app.enviar_mensagem_externa")

    mock_enviar.return_value = "Mensagem simulada enviada com sucesso"

    resultado = processar_envio("joao_kleber@email.com", "Olá João Kleber!")

    mock_enviar.assert_called_once_with("joao_kleber@email.com", "Olá João Kleber!")


    assert resultado == "Mensagem simulada enviada com sucesso"