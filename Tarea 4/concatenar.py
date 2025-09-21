import tkinter as tk
import customtkinter as ctk

class App(ctk.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.title("Concatenador de Texto")

        # Crear cajas de entrada
        self.caja1 = ctk.CTkEntry(self, width=150)
        self.caja1.grid(row=0, column=0, padx=10, pady=10)

        self.caja2 = ctk.CTkEntry(self, width=150)
        self.caja2.grid(row=0, column=1, padx=10, pady=10)

        # Agregar un label con el símbolo "="
        self.igual_label = ctk.CTkLabel(self, text="=", font=("Arial", 18))
        self.igual_label.grid(row=0, column=2, padx=2, pady=10)

        # Crear caja de resultado (solo lectura)
        self.resultado = ctk.CTkEntry(self, state='readonly', width=200)
        self.resultado.grid(row=0, column=3, padx=10, pady=10)

        # Crear botones
        self.concatenar1_btn = ctk.CTkButton(self, text="Concatenar caja 1 + caja 2", command=self.concatenar_normal)
        self.concatenar1_btn.grid(row=1, column=0, padx=10, pady=10)

        self.concatenar2_btn = ctk.CTkButton(self, text="Concatenar caja 2 + caja 1", command=self.concatenar_invertido)
        self.concatenar2_btn.grid(row=1, column=1, padx=10, pady=10)

        self.limpiar_btn = ctk.CTkButton(self, text="Limpiar cajas", command=self.limpiar)
        self.limpiar_btn.grid(row=1, column=2, padx=10, pady=10)

    def concatenar_normal(self):
        texto1 = self.caja1.get()
        texto2 = self.caja2.get()
        resultado = texto1 + " " + texto2
        self.mostrar_resultado(resultado)

    def concatenar_invertido(self):
        texto1 = self.caja1.get()
        texto2 = self.caja2.get()
        resultado = texto2 + " " + texto1
        self.mostrar_resultado(resultado)

    def limpiar(self):
        self.caja1.delete(0, tk.END)
        self.caja2.delete(0, tk.END)
        self.resultado.configure(state='normal')
        self.resultado.delete(0, tk.END)
        self.resultado.configure(state='readonly')

    def mostrar_resultado(self, texto):
        self.resultado.configure(state='normal')
        self.resultado.delete(0, tk.END)
        self.resultado.insert(0, texto)
        self.resultado.configure(state='readonly')

if __name__ == "__main__":
    app = App()
    app.mainloop()
