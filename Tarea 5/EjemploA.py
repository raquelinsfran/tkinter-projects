import tkinter as tk
import customtkinter as ctk
import tkinter.messagebox as tk_messagebox

class App(ctk.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.title("Operaciones Básicas")

        self.caja1 = ctk.CTkEntry(self)
        self.caja1.grid(row=0, column=0, padx=10, pady=10)

        self.caja2 = ctk.CTkEntry(self)
        self.caja2.grid(row=0, column=1, padx=10, pady=10)

        self.resultado = ctk.CTkEntry(self, state='readonly')
        self.resultado.grid(row=0, column=2, padx=10, pady=10)


        self.operacion = tk.StringVar()
        self.operacion.set("+")
        self.suma_btn = tk.Radiobutton(self, text="Suma", variable=self.operacion, value="+")
        self.suma_btn.grid(row=1, column=0, padx=5, pady=5)
        self.resta_btn = tk.Radiobutton(self, text="Resta", variable=self.operacion, value="-")
        self.resta_btn.grid(row=1, column=1, padx=5, pady=5)
        self.multi_btn = tk.Radiobutton(self, text="Multiplicación", variable=self.operacion, value="*")
        self.multi_btn.grid(row=1, column=2, padx=5, pady=5)
        self.div_btn = tk.Radiobutton(self, text="División", variable=self.operacion, value="/")
        self.div_btn.grid(row=1, column=3, padx=5, pady=5)

        # Crear el botón de operar
        self.operar_boton = ctk.CTkButton(self, text="Operar", command=self.operar)
        self.operar_boton.grid(row=2, column=0, columnspan=4, padx=10, pady=10)

    def operar(self):
        try:
            num1 = float(self.caja1.get())
            num2 = float(self.caja2.get())
            operacion = self.operacion.get()
            if operacion == "+":
                resultado = num1 + num2
            elif operacion == "-":
                resultado = num1 - num2
            elif operacion == "*":
                resultado = num1 * num2
            elif operacion == "/":
                if num2 == 0:
                    tk_messagebox.showerror("Error", "No se puede dividir por cero.")
                    return
                resultado = num1 / num2
            else:
                tk_messagebox.showerror("Error", "Operación no válida.")
                return

            self.resultado.configure(state='normal')
            self.resultado.delete(0, tk.END)
            self.resultado.insert(0, str(resultado))
            self.resultado.configure(state='readonly')
        except ValueError:
            tk_messagebox.showerror("Error", "Ingrese números válidos.")

if __name__ == "__main__":
    app = App()
    app.mainloop()