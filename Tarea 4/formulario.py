import tkinter as tk
import customtkinter as ctk

class App(ctk.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.title("Incrementar y Decrementar")

        # Crear caja de entrada para el número base
        self.caja_numero = ctk.CTkEntry(self, width=100)
        self.caja_numero.grid(row=0, column=0, padx=10, pady=10)
        self.caja_numero.insert(0, "0") 

        # Crear caja de entrada para el incremento/decremento
        self.caja_incremento = ctk.CTkEntry(self, width=100)
        self.caja_incremento.grid(row=0, column=1, padx=10, pady=10)
        self.caja_incremento.insert(0, "1")  

        # Etiquetas de contador
        self.incremento_contador = 0
        self.decremento_contador = 0
        self.label_contador = ctk.CTkLabel(self, text="Incrementos: 0 | Decrementos: 0")
        self.label_contador.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

        # Crear botones
        self.incrementar_btn = ctk.CTkButton(self, text="Incrementar", command=self.incrementar)
        self.incrementar_btn.grid(row=2, column=0, padx=10, pady=10)

        self.decrementar_btn = ctk.CTkButton(self, text="Decrementar", command=self.decrementar)
        self.decrementar_btn.grid(row=2, column=1, padx=10, pady=10)

    def incrementar(self):
        try:
            numero = float(self.caja_numero.get())
            incremento = float(self.caja_incremento.get())
            numero += incremento
            self.caja_numero.delete(0, tk.END)
            self.caja_numero.insert(0, str(numero))
            self.incremento_contador += 1
            self.actualizar_contador()
        except ValueError:
            self.caja_numero.insert(0, "0")

    def decrementar(self):
        try:
            numero = float(self.caja_numero.get())
            decremento = float(self.caja_incremento.get())
            numero -= decremento
            self.caja_numero.delete(0, tk.END)
            self.caja_numero.insert(0, str(numero))
            self.decremento_contador += 1
            self.actualizar_contador()
        except ValueError:
            self.caja_numero.insert(0, "0")

    def actualizar_contador(self):
        self.label_contador.configure(text=f"Incrementos: {self.incremento_contador} | Decrementos: {self.decremento_contador}")

if __name__ == "__main__":
    app = App()
    app.mainloop()
