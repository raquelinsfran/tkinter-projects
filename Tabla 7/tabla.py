import tkinter as tk
from tkinter import ttk, messagebox

class CiudadApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Ciudades del Mundo")

        # Campo para el nombre de la ciudad
        tk.Label(self, text="Ciudad:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.nombre_ciudad = tk.Entry(self)
        self.nombre_ciudad.grid(row=0, column=1, padx=10, pady=5)

        # Campo para el nombre de la capital
        tk.Label(self, text="Capital:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.nombre_capital = tk.Entry(self)
        self.nombre_capital.grid(row=0, column=3, padx=10, pady=5)

        # Botones
        self.agregar_btn = tk.Button(self, text="Agregar", command=self.agregar_ciudad)
        self.agregar_btn.grid(row=0, column=4, padx=5, pady=5)

        self.seleccionar_btn = tk.Button(self, text="Seleccionar", command=self.seleccionar_ciudad)
        self.seleccionar_btn.grid(row=0, column=5, padx=5, pady=5)

        self.editar_btn = tk.Button(self, text="Actualizar", command=self.editar_ciudad)
        self.editar_btn.grid(row=0, column=6, padx=5, pady=5)

        self.borrar_btn = tk.Button(self, text="Borrar", command=self.borrar_ciudad)
        self.borrar_btn.grid(row=0, column=7, padx=5, pady=5)

        # Tabla con dos columnas (Nombre de la Ciudad y Capital)
        self.tabla_ciudades = ttk.Treeview(self, columns=("Nombre", "Capital"), show="headings")
        self.tabla_ciudades.heading("Nombre", text="Nombre de la Ciudad")
        self.tabla_ciudades.heading("Capital", text="Capital Asociada")
        self.tabla_ciudades.grid(row=1, column=0, columnspan=8, sticky="nsew", padx=10, pady=10)

        # Scrollbar para la tabla
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tabla_ciudades.yview)
        scrollbar.grid(row=1, column=8, sticky="ns")
        self.tabla_ciudades.configure(yscrollcommand=scrollbar.set)

        self.cargar_ejemplo_datos()

    def cargar_ejemplo_datos(self):
        """Carga ciudades con sus capitales."""
        ciudades_capitales = [("Paraguay", "Asunción"),
                              ("Argentina", "Buenos Aires"),
                              ("Brasil", "Brasilia"),
                              ("Uruguay", "Montevideo")]

        for ciudad, capital in ciudades_capitales:
            self.tabla_ciudades.insert("", "end", values=(ciudad, capital))

    def agregar_ciudad(self):
        """Agrega una ciudad y su capital a la tabla."""
        nombre = self.nombre_ciudad.get().strip()
        capital = self.nombre_capital.get().strip()

        if nombre and capital:
            self.tabla_ciudades.insert("", "end", values=(nombre, capital))
            self.nombre_ciudad.delete(0, tk.END)
            self.nombre_capital.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Ingrese el nombre de la ciudad y su capital.")

    def seleccionar_ciudad(self):
        """Carga los valores de la fila seleccionada en los Entry para editarlos."""
        item_seleccionado = self.tabla_ciudades.focus()
        if item_seleccionado:
            valores = self.tabla_ciudades.item(item_seleccionado, "values")
            if valores:
                self.nombre_ciudad.delete(0, tk.END)
                self.nombre_ciudad.insert(0, valores[0])
                self.nombre_capital.delete(0, tk.END)
                self.nombre_capital.insert(0, valores[1])
        else:
            messagebox.showerror("Error", "Seleccione una ciudad para editar.")

    def editar_ciudad(self):
        """Edita la ciudad y su capital en la tabla."""
        item_seleccionado = self.tabla_ciudades.focus()

        if item_seleccionado:
            nombre_nuevo = self.nombre_ciudad.get().strip()
            capital_nueva = self.nombre_capital.get().strip()

            if nombre_nuevo and capital_nueva:
                self.tabla_ciudades.item(item_seleccionado, values=(nombre_nuevo, capital_nueva))
                self.nombre_ciudad.delete(0, tk.END)
                self.nombre_capital.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Ingrese un nuevo nombre y capital válidos.")
        else:
            messagebox.showerror("Error", "Seleccione una ciudad para editar.")

    def borrar_ciudad(self):
        """Elimina la ciudad seleccionada."""
        item_seleccionado = self.tabla_ciudades.focus()
        if item_seleccionado:
            self.tabla_ciudades.delete(item_seleccionado)
        else:
            messagebox.showerror("Error", "Seleccione una ciudad para borrar.")

if __name__ == "__main__":
    app = CiudadApp()
    app.mainloop()
