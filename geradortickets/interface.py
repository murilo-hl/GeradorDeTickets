import customtkinter as ctk
from tkinter import filedialog, messagebox
from .gerador_pdf import gerar_pdf
from .leitor_excel import ler_planilha
import math
from .validadores import validar_planilha, validar_data
from base import TelaBase, criar_secao
from ajuda import COR_PADRAO, criar_botao_ajuda

COR_MODULO = "#3b82f6"

class Interface(TelaBase):
    def __init__(self, master, controller):
        super().__init__(master, controller, titulo="Gerador de Tickets Rancho", cor_destaque=COR_MODULO)
        self.criar_componentes()


    def configurar_janela(self):

        self.title("Gerador de Tickets Rancho")
        self.geometry("700x500")
        self.resizable(False, False)

    def criar_componentes(self):
        self.criar_cabecalho()
        self.criar_formulario()
        self.criar_resumo()
        self.criar_botao()
        self.criar_rodape()
    
    def criar_cabecalho(self):

        self.frame_cabecalho = ctk.CTkFrame(self)
        self.frame_cabecalho.pack(fill="x", padx=20, pady=(20,10))

        self.label_titulo = ctk.CTkLabel(
            self.frame_cabecalho, 
            text="Gerador de Tickets Rancho",
            font=("Arial",22,"bold")
        )

        self.label_titulo.pack()

    def criar_formulario(self):
        self.frame_formulario = ctk.CTkFrame(self)
        self.frame_formulario.pack(fill="x", padx=20, pady=10)

        self.label_excel = ctk.CTkLabel(
            self.frame_formulario,
            text="Arquivo Excel:",
            font=("Arial", 16)
        )
        
        self.entry_excel = ctk.CTkEntry(
            self.frame_formulario,
            width=450,
        )

        self.button_excel = ctk.CTkButton(
            self.frame_formulario,
            text="SELECIONAR",
            command=self.selecionar_arquivo,
            font=("Arial", 12)
        )

        self.label_data = ctk.CTkLabel(
            self.frame_formulario,
            text="Data limite para retirada:",
            font=("Arial", 16)
        )

        self.entry_data = ctk.CTkEntry(
            self.frame_formulario,
            width=120
        )

        self.label_frase = ctk.CTkLabel(
            self.frame_formulario,
            text="Mensagem do ticket:",
            font=("Arial", 16)
        )

        self.entry_frase = ctk.CTkEntry(
            self.frame_formulario,
            width=450
        )

        self.label_excel.grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.entry_excel.grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.button_excel.grid(row=1, column=1, sticky="w", padx=5, pady=5)
        self.label_data.grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.entry_data.grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.label_frase.grid(row=4, column=0, sticky="w", padx=5, pady=5)
        self.entry_frase.grid(row=5, column=0, sticky="w", padx=5, pady=5)  

    def criar_resumo(self):
        self.frame_resumo = ctk.CTkFrame(self)
        self.frame_resumo.pack(fill="x", padx=20, pady=10)

        self.label_numcolab = ctk.CTkLabel(
            self.frame_resumo,
            text="Colaboradores encontrados: 0",
            font=("Arial", 16)
        )

        self.label_numpag = ctk.CTkLabel(
            self.frame_resumo,
            text="Páginas a serem geradas: 0",
            font=("Arial", 16)
        )

        self.label_numcolab.pack(anchor="w", padx=10, pady=3)
        self.label_numpag.pack(anchor="w", padx=10, pady=3)

    def criar_botao(self):
        self.frame_botao = ctk.CTkFrame(self)
        self.frame_botao.pack(fill="x", padx=20, pady=10)

        self.button_gerartickets = ctk.CTkButton(
            self.frame_botao,
            text="GERAR TICKETS",
            font=("Arial", 20, "bold"),
            width=300,
            command=self.gerar_tickets
        )

        self.button_gerartickets.pack()

    def criar_rodape(self):
        self.frame_rodape = ctk.CTkFrame(self)
        self.frame_rodape.pack(fill="x", padx=20, pady=(20,10))

        self.label_rodape = ctk.CTkLabel(
            self.frame_rodape,
            text="Programa RH-Inteligente | V 0.1.0",
            font=("Arial", 12)
        )

        self.label_rodape.pack(anchor="w", padx=10, pady=3)

    def selecionar_arquivo(self):
        caminho = filedialog.askopenfilename(
            title="Selecione a planilha do Rancho",
            filetypes=[
                ("Arquivos Excel", "*.xlsx")]
        )

        if caminho:

            self.entry_excel.delete(0, "end")
            self.entry_excel.insert(0, caminho)

            try:
                self.df = ler_planilha(caminho)

            except Exception as erro:
                print(f"Erro ao ler a planilha: {erro}")    

            else:
                self.atualizar_resumo()

    def atualizar_resumo(self):
            
            quantidade = len(self.df)

            self.label_numcolab.configure(
                text=f"Colaboradores encontrados: {quantidade}"
            )

            paginas = math.ceil(quantidade / 15)

            self.label_numpag.configure(
                text=f"Páginas a serem geradas: {paginas}"
            )

    def gerar_tickets(self):

        #verifica a frase 

        frase = self.entry_frase.get().strip()

        if not frase:
            frase = "Você faz a diferença!"

        # Verifica se existe planilha carregada

        if not hasattr(self, "df"):

            messagebox.showwarning(
                "Atenção",
                "Selecione uma planilha antes de gerar os tickets."
            )

            return


        # Verifica data

        data = self.entry_data.get()

        valido, mensagem = validar_data(data)


        if not valido:

            messagebox.showwarning(
                "Data inválida",
                mensagem
            )

            return


        # Verifica planilha

        valido, mensagem = validar_planilha(self.df)


        if not valido:

            messagebox.showwarning(
                "Planilha inválida",
                mensagem
            )

            return


        # Escolher local para salvar

        caminho = filedialog.asksaveasfilename(

            title="Salvar tickets",

            defaultextension=".pdf",

            filetypes=[
                ("Arquivo PDF", "*.pdf")
            ],

            initialfile="TicketsRancho.pdf"

        )


        if not caminho:
            return


        # Gerar PDF
        if "Setor" in self.df.columns:
            coluna_info = "Setor"
        else:
            coluna_info = "Gestor"

        gerar_pdf(
            self.df.to_dict("records"),
            data,
            caminho,
            coluna_info,
            frase
        )


        # Resultado

        colaboradores = len(self.df)

        paginas = (colaboradores + 14) // 15


        messagebox.showinfo(

            "Sucesso",

            f"Tickets gerados com sucesso!\n\n"
            f"Colaboradores: {colaboradores}\n"
            f"Páginas geradas: {paginas}"

        )

    