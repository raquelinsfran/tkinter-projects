import tkinter as tk
from tkinter import ttk, messagebox

class RegistroPesoApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Registro de Peso")
        self.geometry("650x500")

        # Lista para almacenar los datos
        self.datos = []

        # Etiqueta y entrada para el Día
        tk.Label(self, text="Día:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.dia_entry = tk.Entry(self)
        self.dia_entry.grid(row=0, column=1, padx=10, pady=5)

        # Etiqueta y entrada para el Peso
        tk.Label(self, text="Peso (kg):").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.peso_entry = tk.Entry(self)
        self.peso_entry.grid(row=1, column=1, padx=10, pady=5)

        # RadioButtons para cambio de peso
        self.opcion_peso = tk.StringVar(value="Mantuvo")  

        tk.Label(self, text="Cambio de peso:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        tk.Radiobutton(self, text="Bajó", variable=self.opcion_peso, value="Bajó").grid(row=2, column=1, sticky="w")
        tk.Radiobutton(self, text="Mantuvo", variable=self.opcion_peso, value="Mantuvo").grid(row=2, column=2, sticky="w")
        tk.Radiobutton(self, text="Subió", variable=self.opcion_peso, value="Subió").grid(row=2, column=3, sticky="w")

        # Botón para agregar los datos
        self.agregar_btn = tk.Button(self, text="Agregar", command=self.agregar_datos)
        self.agregar_btn.grid(row=3, column=0, columnspan=4, pady=10)

        # Tabla para mostrar los datos
        self.tabla_datos = ttk.Treeview(self, columns=("Día", "Peso", "Estado"), show="headings")
        self.tabla_datos.heading("Día", text="Día")
        self.tabla_datos.heading("Peso", text="Peso (kg)")
        self.tabla_datos.heading("Estado", text="Cambio de peso")
        self.tabla_datos.grid(row=4, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

    def agregar_datos(self):
        """Agrega los datos ingresados a la tabla"""
        dia = self.dia_entry.get().strip()
        peso = self.peso_entry.get().strip()
        estado = self.opcion_peso.get()

        if dia and peso:
            try:
                float(peso)  # Verificar que el peso es un número válido
                self.datos.append((dia, peso, estado))
                self.tabla_datos.insert("", "end", values=(dia, peso, estado))

                # Limpiar entradas
                self.dia_entry.delete(0, tk.END)
                self.peso_entry.delete(0, tk.END)
            except ValueError:
                messagebox.showerror("Error", "Ingrese un peso válido.")
        else:
            messagebox.showerror("Error", "Complete todos los campos.")

if __name__ == "__main__":
    app = RegistroPesoApp()
    app.mainloop()
