import tkinter as tk

class VentanaTerciaria(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title("Seleccionar opción")

        self.label = tk.Label(self, text="Elija una opción:")
        self.label.grid(row=0, column=0, padx=10, pady=10)

        self.opciones = ["Opción 1", "Opción 2", "Opción 3"]
        self.opcion_var = tk.StringVar(value=self.opciones[0])

        self.menu = tk.OptionMenu(self, self.opcion_var, *self.opciones)
        self.menu.grid(row=1, column=0, padx=10, pady=10)

        self.boton_seleccionar = tk.Button(self, text="Seleccionar", command=self.enviar_opcion)
        self.boton_seleccionar.grid(row=2, column=0, padx=10, pady=10)

    def enviar_opcion(self):
        self.parent.actualizar_opcion(self.opcion_var.get())
        self.destroy()
