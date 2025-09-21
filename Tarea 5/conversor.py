import tkinter as tk
import customtkinter as ctk
import tkinter.messagebox as tk_messagebox

class ConversorMedidas(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Conversor de Medidas")

        # Entrada de valor a convertir
        ctk.CTkLabel(self, text="Ingrese el valor numérico:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.valor_entry = ctk.CTkEntry(self, width=120)
        self.valor_entry.grid(row=0, column=1, padx=10, pady=10, columnspan=3, sticky="w")
        self.valor_entry.insert(0, "1.0") 

        # Unidades de origen
        ctk.CTkLabel(self, text="Unidad de origen:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.unidad_origen = tk.StringVar(value="m") 

        origen_frame = ctk.CTkFrame(self)
        origen_frame.grid(row=1, column=1, columnspan=3, padx=10, pady=5, sticky="w")
        tk.Radiobutton(origen_frame, text="cm", variable=self.unidad_origen, value="cm").pack(side="left", padx=5)
        tk.Radiobutton(origen_frame, text="m", variable=self.unidad_origen, value="m").pack(side="left", padx=5)
        tk.Radiobutton(origen_frame, text="Km", variable=self.unidad_origen, value="km").pack(side="left", padx=5)

        # Unidades de destino
        ctk.CTkLabel(self, text="Unidad de destino:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.unidad_destino = tk.StringVar(value="km")  

        destino_frame = ctk.CTkFrame(self)
        destino_frame.grid(row=2, column=1, columnspan=3, padx=10, pady=5, sticky="w")
        tk.Radiobutton(destino_frame, text="cm", variable=self.unidad_destino, value="cm").pack(side="left", padx=5)
        tk.Radiobutton(destino_frame, text="m", variable=self.unidad_destino, value="m").pack(side="left", padx=5)
        tk.Radiobutton(destino_frame, text="Km", variable=self.unidad_destino, value="km").pack(side="left", padx=5)

        # Botón para convertir 
        self.convertir_btn = ctk.CTkButton(self, text="Convertir", command=self.convertir)
        self.convertir_btn.grid(row=3, column=0, columnspan=4, padx=10, pady=10)

        # Campo de resultado 
        ctk.CTkLabel(self, text="Resultado:").grid(row=4, column=0, padx=10, pady=10, sticky="e")
        self.resultado_entry = ctk.CTkEntry(self, state="readonly", width=120)
        self.resultado_entry.grid(row=4, column=1, columnspan=3, padx=10, pady=5, sticky="w")
        self.resultado_entry.configure(state="normal")
        self.resultado_entry.insert(0, "0.001")  
        self.resultado_entry.configure(state="readonly")

    def convertir(self):
        try:
            valor = float(self.valor_entry.get())
            unidad_origen = self.unidad_origen.get()
            unidad_destino = self.unidad_destino.get()

            factores = {
                "cm": {"m": 0.01, "km": 0.00001, "cm": 1},
                "m": {"cm": 100, "km": 0.001, "m": 1},
                "km": {"cm": 100000, "m": 1000, "km": 1}
            }

            if unidad_origen in factores and unidad_destino in factores[unidad_origen]:
                resultado = valor * factores[unidad_origen][unidad_destino]
                self.resultado_entry.configure(state="normal")
                self.resultado_entry.delete(0, tk.END)
                self.resultado_entry.insert(0, str(resultado))
                self.resultado_entry.configure(state="readonly")
            else:
                tk_messagebox.showerror("Error", "Conversión no válida.")

        except ValueError:
            tk_messagebox.showerror("Error", "Ingrese un número válido.")

if __name__ == "__main__":
    app = ConversorMedidas()
    app.mainloop()
