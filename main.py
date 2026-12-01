import ctypes

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

import customtkinter as ctk
from pathlib import Path
from base import TelaBase, ALTURA_BARRA_TOPO
from geradortickets.interface import Interface as TelaGeradorTickets

DIR_BASE = Path(__file__).resolve().parent

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class AppModulo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Gerador de Tickets Rancho - RH Inteligente")

        icone = DIR_BASE / "ico" / "icone.ico"
        if icone.exists():
            self.after(250, lambda: self.iconbitmap(str(icone)))

        self.tamanho_modulo = (800, 750)

        container = ctk.CTkFrame(self, fg_color="transparent")
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.tela_modulo = TelaGeradorTickets(container, self)
        self.tela_modulo.grid(row=0, column=0, sticky="nsew")
        self.tela_modulo.tkraise()

        largura, altura = self.tamanho_modulo
        altura += ALTURA_BARRA_TOPO
        self._centralizar(largura, altura)

    def mostrar_tela(self, _chave=None):
        # Em modo módulo único, garante que a tela do módulo continue visível
        self.tela_modulo.tkraise()

    def _centralizar(self, largura, altura):
        self.update_idletasks()
        largura_tela = self.winfo_screenwidth()
        altura_tela = self.winfo_screenheight()

        margem_reservada = 80
        altura_disponivel = altura_tela - margem_reservada

        largura = min(largura, largura_tela)
        altura = min(altura, altura_disponivel)

        x = (largura_tela // 2) - (largura // 2)
        y = max(0, (altura_disponivel // 2) - (altura // 2))

        self.geometry(f"{largura}x{altura}+{x}+{y}")


if __name__ == "__main__":
    app = AppModulo()
    app.mainloop()