from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, A4

from config import *
from utilitarios import limitar_texto



def gerar_pdf(colaboradores, data_limite, caminho):

    # Configuração da página
    largura_pagina, altura_pagina = landscape(A4)


    pdf = canvas.Canvas(
        caminho,
        pagesize=(largura_pagina, altura_pagina)
    )


    # Conversão dos tamanhos reais
    largura_ticket = TICKET_WIDTH_CM * CM_TO_PT
    altura_ticket = TICKET_HEIGHT_CM * CM_TO_PT


    for indice, colaborador in enumerate(colaboradores):


        # posição dentro da página
        posicao = indice % TICKETS_POR_PAGINA


        coluna = posicao % COLUNAS
        linha = posicao // COLUNAS


        x = coluna * largura_ticket

        y = altura_pagina - ((linha + 1) * altura_ticket)



        desenhar_ticket(
            pdf,
            x,
            y,
            largura_ticket,
            altura_ticket,
            colaborador,
            data_limite
        )


        # terminou a página
        if posicao == TICKETS_POR_PAGINA - 1:

            pdf.showPage()



    # caso a última página não tenha completado 15 tickets
    pdf.save()



def desenhar_ticket(
        pdf,
        x,
        y,
        largura,
        altura,
        colaborador,
        data_limite
):


    # Borda do ticket

    pdf.rect(
        x,
        y,
        largura,
        altura
    )


    # Título

    pdf.setFont(
        "Helvetica-Bold",
        FONT_TITULO
    )


    pdf.drawCentredString(
        x + largura / 2,
        y + altura - 20,
        TITULO
    )


    # Empresa

    pdf.setFont(
        "Helvetica",
        FONT_TEXTO
    )


    pdf.drawString(
        x + 10,
        y + altura - 40,
        EMPRESA
    )


    # Dados colaborador

    nome = limitar_texto(
        colaborador["Nome"],
        MAX_NOME
    )


    setor = limitar_texto(
        colaborador["Setor"],
        MAX_SETOR
    )


    pdf.drawString(
        x + 10,
        y + altura - 60,
        f"Nome: {nome}"
    )


    pdf.drawString(
        x + 10,
        y + altura - 75,
        f"Setor: {setor}"
    )


    pdf.drawString(
        x + 10,
        y + altura - 90,
        f"Retirada até: {data_limite}"
    )