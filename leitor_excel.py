import pandas as pd


def ler_planilha(caminho):

    try:
        df = pd.read_excel(caminho)

    except Exception:
        raise Exception(
            "Não foi possível abrir a planilha."
        )


    # Validação do cabeçalho
    if df.columns[0] != "Nome":
        raise Exception(
            "A primeira coluna da planilha deve ser 'Nome'."
        )

    if df.columns[1] != "Setor":
        raise Exception(
            "A segunda coluna da planilha deve ser 'Setor'."
        )


    # Mantém apenas as colunas necessárias
    df = df[["Nome", "Setor"]]


    # Limpeza dos dados
    df["Nome"] = df["Nome"].astype(str).str.strip()
    df["Setor"] = df["Setor"].astype(str).str.strip()


    # Remove linhas inválidas
    df = df[
        (df["Nome"] != "") &
        (df["Setor"] != "")
    ]


    if df.empty:
        raise Exception(
            "A planilha não possui colaboradores válidos."
        )


    return df