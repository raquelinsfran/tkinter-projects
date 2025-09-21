import tkinter as tk

class VentanaCuaternaria(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("División")

        tk.Label(self, text="Dividendo:").grid(row=0, column=0, padx=10, pady=10)
        self.entrada1 = tk.Entry(self)
        self.entrada1.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self, text="Divisor:").grid(row=1, column=0, padx=10, pady=10)
        self.entrada2 = tk.Entry(self)
        self.entrada2.grid(row=1, column=1, padx=10, pady=10)

        tk.Button(self, text="Dividir", command=self.dividir).grid(row=2, column=0, columnspan=2, padx=10, pady=10)

        self.resultado_label = tk.Label(self, text="Resultado: ")
        self.resultado_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

    def dividir(self):
        try:
            num1 = float(self.entrada1.get())
            num2 = float(self.entrada2.get())
            if num2 == 0:
                self.resultado_label.config(text="Error: División por cero")
            else:
                resultado = num1 / num2
                self.resultado_label.config(text=f"Resultado: {resultado}")
        except ValueError:
            self.resultado_label.config(text="Ingrese números válidos")
