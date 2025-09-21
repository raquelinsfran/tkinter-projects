import tkinter as tk
import customtkinter as ctk

class App(ctk.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.slider = tk.Scale(self, from_=0, to=100, orient="horizontal", command=self.actualizar_valor)
        self.slider.grid(row=0, column=0, padx=10, pady=10)

        self.valor_texto = ctk.CTkEntry(self, state='readonly')
        self.valor_texto.grid(row=1, column=0, padx=10, pady=10)

        self.actualizar_valor()

    def actualizar_valor(self, *args):
        valor = self.slider.get()
        self.valor_texto.configure(state='normal')
        self.valor_texto.delete(0, tk.END)
        self.valor_texto.insert(0, str(valor))
        self.valor_texto.configure(state='readonly')

if __name__ == "__main__":
    app = App()
    app.mainloop()