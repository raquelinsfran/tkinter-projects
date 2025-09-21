import tkinter as tk
import customtkinter as ctk

class CurrencyConverter(ctk.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.title("Conversor de Monedas")

        # Etiquetas y cajas de texto para las cotizaciones
        ctk.CTkLabel(self, text="Cotización en Peso $:").grid(row=0, column=0, padx=10, pady=5)
        self.cotizacion_peso = ctk.CTkEntry(self, width=100)
        self.cotizacion_peso.grid(row=0, column=1, padx=10, pady=5)

        ctk.CTkLabel(self, text="Cotización en Dólar US$:").grid(row=1, column=0, padx=10, pady=5)
        self.cotizacion_dolar = ctk.CTkEntry(self, width=100)
        self.cotizacion_dolar.grid(row=1, column=1, padx=10, pady=5)

        ctk.CTkLabel(self, text="Cotización en Euro €:").grid(row=2, column=0, padx=10, pady=5)
        self.cotizacion_euro = ctk.CTkEntry(self, width=100)
        self.cotizacion_euro.grid(row=2, column=1, padx=10, pady=5)

        # Etiqueta y caja de texto para el monto en guaraníes
        ctk.CTkLabel(self, text="Monto en Guaraníes ₲:").grid(row=3, column=0, padx=10, pady=5)
        self.monto_guaranies = ctk.CTkEntry(self, width=100)
        self.monto_guaranies.grid(row=3, column=1, padx=10, pady=5)

        # Botón para realizar la conversión
        self.convertir_btn = ctk.CTkButton(self, text="Convertir", command=self.convertir)
        self.convertir_btn.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

        # Etiquetas y cajas de texto para mostrar los resultados
        ctk.CTkLabel(self, text="₲ en Pesos $:").grid(row=5, column=0, padx=10, pady=5)
        self.resultado_peso = ctk.CTkEntry(self, width=100, state='readonly')
        self.resultado_peso.grid(row=5, column=1, padx=10, pady=5)

        ctk.CTkLabel(self, text="₲ en Dólares US$:").grid(row=6, column=0, padx=10, pady=5)
        self.resultado_dolar = ctk.CTkEntry(self, width=100, state='readonly')
        self.resultado_dolar.grid(row=6, column=1, padx=10, pady=5)

        ctk.CTkLabel(self, text="₲ en Euros €:").grid(row=7, column=0, padx=10, pady=5)
        self.resultado_euro = ctk.CTkEntry(self, width=100, state='readonly')
        self.resultado_euro.grid(row=7, column=1, padx=10, pady=5)

    def convertir(self):
        try:
            guaranies = float(self.monto_guaranies.get())
            cot_peso = float(self.cotizacion_peso.get())
            cot_dolar = float(self.cotizacion_dolar.get())
            cot_euro = float(self.cotizacion_euro.get())

            resultado_peso = guaranies / cot_peso
            resultado_dolar = guaranies / cot_dolar
            resultado_euro = guaranies / cot_euro

            self.mostrar_resultados(resultado_peso, resultado_dolar, resultado_euro)
        except ValueError:
            self.mostrar_resultados("Error", "Error", "Error")

    def mostrar_resultados(self, peso, dolar, euro):
        self.resultado_peso.configure(state='normal')
        self.resultado_peso.delete(0, tk.END)
        self.resultado_peso.insert(0, str(peso))
        self.resultado_peso.configure(state='readonly')

        self.resultado_dolar.configure(state='normal')
        self.resultado_dolar.delete(0, tk.END)
        self.resultado_dolar.insert(0, str(dolar))
        self.resultado_dolar.configure(state='readonly')

        self.resultado_euro.configure(state='normal')
        self.resultado_euro.delete(0, tk.END)
        self.resultado_euro.insert(0, str(euro))
        self.resultado_euro.configure(state='readonly')

if __name__ == "__main__":
    app = CurrencyConverter()
    app.mainloop()
