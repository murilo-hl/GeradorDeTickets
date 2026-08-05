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

    if df.columns[1] not in ["Setor", "Gestor"]:
        raise Exception(
            "A segunda coluna da planilha deve ser 'Setor' ou 'Gestor'."
        )


    # Mantém apenas as colunas necessárias
    coluna_info = df.columns[1]

    df = df[["Nome", coluna_info]]


    # Limpeza dos dados
    df["Nome"] = df["Nome"].fillna("").astype(str).str.strip()
    df[coluna_info] = df[coluna_info].astype(str).str.strip()


    # Remove linhas inválidas
    df = df[
        (df["Nome"] != "") |
        (df[coluna_info] != "")
    ]


    if df.empty:
        raise Exception(
            "A planilha não possui colaboradores válidos."
        )


    return df