import tkinter as tk
import customtkinter as ctk
import tkinter.messagebox as tk_messagebox
from VentanaSecundaria import VentanaSecundaria
from VentanaTerciaria import VentanaTerciaria
from VentanaCuaternaria import VentanaCuaternaria

class App(ctk.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.title("Operaciones Matemáticas")

        # Labels
        self.label1 = ctk.CTkLabel(self, text="Número 1:")
        self.label1.grid(row=0, column=0, padx=10, pady=10)

        self.label2 = ctk.CTkLabel(self, text="Número 2:")
        self.label2.grid(row=0, column=1, padx=10, pady=10)

        self.label_resultado = ctk.CTkLabel(self, text="Resultado:")
        self.label_resultado.grid(row=0, column=2, padx=10, pady=10)

        # Entradas
        self.caja1 = ctk.CTkEntry(self)
        self.caja1.grid(row=1, column=0, padx=10, pady=10)

        self.caja2 = ctk.CTkEntry(self)
        self.caja2.grid(row=1, column=1, padx=10, pady=10)

        self.resultado = ctk.CTkEntry(self, state='readonly')
        self.resultado.grid(row=1, column=2, padx=10, pady=10)

        # Botones
        self.sumaboton = ctk.CTkButton(self, text="Sumar", command=self.sumar)
        self.sumaboton.grid(row=2, column=0, columnspan=3, padx=10, pady=10)

        self.mostrar_ventana_boton = tk.Button(self, text="Multiplicar", command=self.mostrar_segunda_ventana)
        self.mostrar_ventana_boton.grid(row=3, column=0, padx=10, pady=10)

        self.mostrar_tercera_ventana_boton = tk.Button(self, text="Seleccionar opción", command=self.mostrar_tercera_ventana)
        self.mostrar_tercera_ventana_boton.grid(row=3, column=1, padx=10, pady=10)

        self.mostrar_cuarta_ventana_boton = tk.Button(self, text="Dividir", command=self.mostrar_cuarta_ventana)
        self.mostrar_cuarta_ventana_boton.grid(row=3, column=2, padx=10, pady=10)

        # Etiqueta para opción seleccionada
        self.opcion_seleccionada = tk.StringVar()
        self.etiqueta_opcion = tk.Label(self, text="Opción seleccionada: Ninguna")
        self.etiqueta_opcion.grid(row=4, column=0, columnspan=3, padx=10, pady=10)

    def sumar(self):
        try:
            num1 = float(self.caja1.get())
            num2 = float(self.caja2.get())
            r = num1 + num2
            self.resultado.configure(state='normal')
            self.resultado.delete(0, tk.END)
            self.resultado.insert(0, str(r))
            self.resultado.configure(state='readonly')
        except ValueError:
            tk_messagebox.showerror("Error", "Ingrese números válidos.")

    def mostrar_segunda_ventana(self):
        segunda_ventana = VentanaSecundaria(self)
        segunda_ventana.transient(self)
        segunda_ventana.grab_set()
        self.wait_window(segunda_ventana)

    def mostrar_tercera_ventana(self):
        tercera_ventana = VentanaTerciaria(self)
        tercera_ventana.transient(self)
        tercera_ventana.grab_set()
        self.wait_window(tercera_ventana)

    def mostrar_cuarta_ventana(self):
        cuarta_ventana = VentanaCuaternaria(self)
        cuarta_ventana.transient(self)
        cuarta_ventana.grab_set()
        self.wait_window(cuarta_ventana)

    def actualizar_opcion(self, opcion):
        self.opcion_seleccionada.set(opcion)
        self.etiqueta_opcion.config(text=f"Opción seleccionada: {opcion}")

if __name__ == "__main__":
    app = App()
    app.mainloop()
