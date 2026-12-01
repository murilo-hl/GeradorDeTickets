"""
ajuda.py
-----------------------------------------------------------
Botão "?" + janela de ajuda reutilizável.
"""
import customtkinter as ctk

COR_PADRAO = "#3b82f6"

_janela_atual = None   # guarda a janela aberta para nunca haver duas ao mesmo tempo


class JanelaAjuda(ctk.CTkToplevel):
    def __init__(self, master, titulo, secoes, cor):
        super().__init__(master)

        self.title(f"Ajuda - {titulo}")
        self.geometry("520x540")
        self.resizable(False, False)

        # transient: a janela de ajuda fica sempre na frente da janela principal,
        # mas NÃO bloqueia: dá para ler a ajuda e preencher os campos ao mesmo tempo.
        self.transient(master)
        self.bind("<Escape>", lambda e: self.destroy())

        ctk.CTkLabel(
            self, text=titulo, font=("Arial", 20, "bold")
        ).pack(padx=20, pady=(18, 0))

        ctk.CTkLabel(
            self, text="Como usar esta automação",
            font=("Arial", 13), text_color="gray"
        ).pack(pady=(0, 8))

        # Área rolável: funciona mesmo se o texto ficar grande
        area = ctk.CTkScrollableFrame(self, fg_color="transparent")
        area.pack(fill="both", expand=True, padx=14, pady=(0, 6))

        for cabecalho, texto in secoes:
            ctk.CTkLabel(
                area, text=cabecalho, font=("Arial", 15, "bold"),
                text_color=cor, anchor="w"
            ).pack(fill="x", padx=8, pady=(12, 2))

            ctk.CTkLabel(
                area, text=texto, font=("Arial", 13),
                anchor="w", justify="left", wraplength=440
            ).pack(fill="x", padx=8)

        ctk.CTkButton(
            self, text="ENTENDI", width=140, fg_color=cor, command=self.destroy
        ).pack(pady=(6, 16))

        self._centralizar(master)

        # O CustomTkinter às vezes deixa a janela atrás da principal no Windows
        self.after(200, self._trazer_para_frente)

    def _centralizar(self, master):
        self.update_idletasks()
        x = master.winfo_rootx() + (master.winfo_width() - self.winfo_width()) // 2
        y = master.winfo_rooty() + (master.winfo_height() - self.winfo_height()) // 2
        self.geometry(f"+{max(x, 0)}+{max(y, 0)}")

    def _trazer_para_frente(self):
        self.lift()
        self.focus()


def abrir_ajuda(widget, titulo, secoes, cor=COR_PADRAO):
    global _janela_atual

    # Fecha a ajuda anterior (de outro módulo, por exemplo) antes de abrir a nova
    if _janela_atual is not None and _janela_atual.winfo_exists():
        _janela_atual.destroy()

    _janela_atual = JanelaAjuda(widget.winfo_toplevel(), titulo, secoes, cor)


def criar_botao_ajuda(parent, titulo, secoes, cor=COR_PADRAO):
    """Cria o botão redondo '?' no canto superior direito do `parent`."""
    botao = ctk.CTkButton(
        parent,
        text="?",
        width=32,
        height=32,
        corner_radius=16,
        font=("Arial", 16, "bold"),
        fg_color=cor,
        command=lambda: abrir_ajuda(parent, titulo, secoes, cor)
    )
    botao.place(relx=1.0, x=-6, y=6, anchor="ne")
    return botao