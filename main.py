import customtkinter as ctk
from interface import Interface

# Define a aparência da aplicação
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


def main():
    app = Interface()
    app.mainloop()


if __name__ == "__main__":
    main()