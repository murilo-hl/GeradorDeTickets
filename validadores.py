from datetime import datetime

def validar_planilha(df):

    if "Nome" not in df.columns:
        return False, "A planilha precisa possuir a coluna Nome."

    if "Setor" not in df.columns and "Gestor" not in df.columns:
        return False, "A planilha precisa possuir a coluna Setor ou Gestor."

    if df.empty:
        return False, "A planilha está vazia."

    if df["Nome"].isna().any():
        return False, "Existem colaboradores sem nome."

    return True, "Planilha válida."

    for coluna in colunas_obrigatorias:

        if coluna not in df.columns:
            return False, f"A planilha precisa possuir a coluna '{coluna}'."


    # Remove linhas totalmente vazias

    df = df.dropna(
        how="all"
    )


    # Verifica nomes vazios

    nomes_vazios = df["Nome"].isna().sum()

    if nomes_vazios > 0:

        return False, "Foram encontrados colaboradores sem nome."


    # Verifica se existem colaboradores

    if len(df) == 0:

        return False, "A planilha não possui colaboradores."


    return True, "Planilha validada com sucesso."



def validar_data(data):

    if not data:

        return False, "Informe a data limite para retirada."


    try:

        datetime.strptime(
            data,
            "%d/%m/%Y"
        )

        return True, "Data válida."


    except ValueError:

        return False, "Data inválida. Utilize o formato DD/MM/AAAA."