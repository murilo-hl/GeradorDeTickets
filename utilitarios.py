def limitar_texto(texto, limite):

    texto = str(texto)

    if len(texto) <= limite:
        return texto

    return texto[:limite-3] + "..."