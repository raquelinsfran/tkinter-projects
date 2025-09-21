import tkinter as tk

class VentanaSecundaria(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Multiplicación")

        self.label = tk.Label(self, text="Ingrese un número:")
        self.label.grid(row=0, column=0, padx=10, pady=10)

        self.entrada = tk.Entry(self)
        self.entrada.grid(row=0, column=1, padx=10, pady=10)

        self.boton_calcular = tk.Button(self, text="Multiplicar por 2", command=self.multiplicar)
        self.boton_calcular.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

        self.resultado_label = tk.Label(self, text="Resultado: ")
        self.resultado_label.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

    def multiplicar(self):
        try:
            numero = float(self.entrada.get())
            resultado = numero * 2
            self.resultado_label.config(text=f"Resultado: {resultado}")
        except ValueError:
            self.resultado_label.config(text="Ingrese un número válido")
