import tkinter as tk 

class Aplicacion(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Aplicación Principal")
        self.geometry("300x200")

        self.boton_abrir = tk.Button(self, text="Abrir Ventana Secundaria", command=self.abrir_ventana_secundaria)
        self.boton_abrir.pack(pady=50)

    def abrir_ventana_secundaria(self):
        ventana_secundaria = VentanaSecundaria(self)
        ventana_secundaria.transient(self)  # Vincula la ventana secundaria a la principal
        ventana_secundaria.grab_set()  # Bloquea la interacción con la principal
        self.wait_window(ventana_secundaria)  # Espera hasta que la secundaria se cierre

class VentanaSecundaria(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("Transcribir Texto")
        self.geometry("300x150")

        self.caja1 = tk.Entry(self)
        self.caja1.grid(row=0, column=0, padx=10, pady=10)

        self.caja2 = tk.Entry(self)
        self.caja2.grid(row=1, column=0, padx=10, pady=10)

        # Bind de los eventos en caja1
        self.caja1.bind("<KeyPress>", self.tecla_presionada)
        self.caja1.bind("<Key>", self.transcribir_texto)
        self.caja1.bind("<KeyRelease>", self.tecla_soltada)
        self.caja1.bind("<Return>", self.borrar_contenido) 

    def tecla_presionada(self, event):
        """Se ejecuta cuando una tecla es presionada."""
        print(f"Tecla presionada: {event.keysym}")

    def transcribir_texto(self, event):
        """Transcribe el texto de caja1 a caja2 en tiempo real."""
        texto = self.caja1.get()
        self.caja2.delete(0, tk.END)
        self.caja2.insert(0, texto)

    def tecla_soltada(self, event):
        """Se ejecuta cuando una tecla es soltada."""
        print(f"Tecla soltada: {event.keysym}")

    def borrar_contenido(self, event):
        """Borra el contenido de ambas cajas al presionar Enter."""
        self.caja1.delete(0, tk.END)
        self.caja2.delete(0, tk.END)
        return "break"  # Evita que Enter agregue una nueva línea en consola

if __name__ == "__main__":
    app = Aplicacion()
    app.mainloop()
