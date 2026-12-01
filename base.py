import customtkinter as ctk

ALTURA_BARRA_TOPO = 48

# Mesma cor de fundo usada na Home (TelaHome), pra manter o launcher
# visualmente consistente entre a tela inicial e os módulos.
COR_FUNDO_CONTEUDO = ("#f2f2f2", "#1a1a1a")


class TelaBase(ctk.CTkFrame):
    """
    Toda tela de modulo herda daqui. Fornece:
    - barra fixa no topo, com o botao "Inicio"
    - self.conteudo: uma area ROLAVEL onde a interface do modulo
      deve colocar todos os seus widgets (no lugar de usar 'self' direto)
    """

    def __init__(self, master, controller, titulo="", cor_destaque="#3b82f6"):
        super().__init__(master)
        self.controller = controller
        self.cor_destaque = cor_destaque

        barra_topo = ctk.CTkFrame(self, height=ALTURA_BARRA_TOPO, fg_color="transparent")
        barra_topo.pack(fill="x", side="top")
        barra_topo.pack_propagate(False)

        btn_voltar = ctk.CTkButton(
            barra_topo,
            text="← Início",
            width=90,
            fg_color="transparent",
            border_width=1,
            border_color=("gray70", "gray35"),
            text_color=("gray10", "gray90"),
            hover_color=("gray85", "gray25"),
            command=lambda: controller.mostrar_tela("home"),
        )
        btn_voltar.pack(side="left", padx=10, pady=8)

        if titulo:
            # pequena faixa colorida antes do título, pra reforçar a
            # identidade do módulo (mesma cor usada no card da Home)
            faixa = ctk.CTkFrame(barra_topo, width=4, height=18, fg_color=cor_destaque, corner_radius=2)
            faixa.pack(side="left", padx=(8, 6), pady=8)

            ctk.CTkLabel(
                barra_topo, text=titulo, font=ctk.CTkFont(size=16, weight="bold")
            ).pack(side="left", padx=(0, 5))

        # area rolavel: a interface de cada modulo deve usar "self.conteudo"
        # como pai dos seus widgets, no lugar de "self"
        self.conteudo = ctk.CTkScrollableFrame(self, fg_color=COR_FUNDO_CONTEUDO)
        self.conteudo.pack(fill="both", expand=True, side="top")


def criar_secao(pai, titulo_secao=None, **pack_kwargs):
    """
    Cria uma "caixa" padronizada (borda + cantos arredondados) para agrupar
    widgets de uma seção do formulário, com título opcional acima, e retorna
    o frame de CONTEÚDO onde os widgets da seção devem ser colocados.

    Importante: o frame retornado só contém os widgets que você adicionar
    depois (pode usar .grid() ou .pack() livremente nele) — o título fica
    num frame separado, então não há conflito de geometry manager.

    Uso: self.frame_formulario = criar_secao(self.conteudo, "Dados de entrada")
         self.label_excel.grid(...)  # dentro de self.frame_formulario, normalmente
    """
    padrao = dict(fill="x", padx=20, pady=10)
    padrao.update(pack_kwargs)

    frame_externo = ctk.CTkFrame(pai, corner_radius=12, border_width=1,
                                  border_color=("gray80", "gray25"))
    frame_externo.pack(**padrao)

    if titulo_secao:
        ctk.CTkLabel(
            frame_externo, text=titulo_secao,
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w", text_color=("gray20", "gray80")
        ).pack(anchor="w", padx=16, pady=(14, 4))

    frame_conteudo = ctk.CTkFrame(frame_externo, fg_color="transparent")
    frame_conteudo.pack(fill="x", padx=0, pady=(0, 14))

    return frame_conteudo


class TelaEmConstrucao(TelaBase):
    """
    Tela padrão para módulos ainda não desenvolvidos. Mostra o título,
    uma descrição do que o módulo vai fazer e um aviso de "em construção",
    seguindo o mesmo padrão visual das telas já prontas.
    """

    def __init__(self, master, controller, titulo, descricao, cor_destaque="#f59e0b"):
        super().__init__(master, controller, titulo=titulo, cor_destaque=cor_destaque)

        frame = ctk.CTkFrame(self.conteudo, fg_color="transparent")
        frame.pack(fill="both", expand=True, pady=80)

        selo = ctk.CTkLabel(
            frame, text="🚧", width=72, height=72,
            corner_radius=36, fg_color=cor_destaque,
            font=ctk.CTkFont(size=28)
        )
        selo.pack(pady=(0, 20))

        ctk.CTkLabel(
            frame, text=titulo,
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=(0, 8))

        ctk.CTkLabel(
            frame, text=descricao, text_color="gray",
            font=ctk.CTkFont(size=14), wraplength=480, justify="center"
        ).pack(pady=(0, 16))

        ctk.CTkLabel(
            frame, text="Módulo em construção",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=cor_destaque
        ).pack()