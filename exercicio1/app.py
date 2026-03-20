def enviar_mensagem_externa(destinatario: str, conteudo: str) -> str:
    return f"Mensagem enviada para {destinatario}: {conteudo}"


def processar_envio(destinatario: str, texto: str) -> str:
    resultado = enviar_mensagem_externa(destinatario, texto)
    return resultado
