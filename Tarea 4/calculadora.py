import tkinter as tk
import customtkinter as ctk
import tkinter.messagebox as tk_messagebox

class App(ctk.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.title("Calculadora Básica")

        # Crear cajas de entrada
        self.caja1 = ctk.CTkEntry(self, width=100)
        self.caja1.grid(row=0, column=0, padx=10, pady=10)

        self.caja2 = ctk.CTkEntry(self, width=100)
        self.caja2.grid(row=0, column=1, padx=10, pady=10)

        # Agregar un label con el símbolo "="
        self.igual_label = ctk.CTkLabel(self, text="=", font=("Arial", 18))
        self.igual_label.grid(row=0, column=2, padx=3, pady=10)

        # Crear caja de resultado (solo lectura)
        self.resultado = ctk.CTkEntry(self, state='readonly', width=100)
        self.resultado.grid(row=0, column=3, padx=10, pady=10)

        # Crear botones de operaciones
        self.sumaboton = ctk.CTkButton(self, text="Sumar", command=lambda: self.operar("sumar"))
        self.sumaboton.grid(row=1, column=0, padx=10, pady=10)

        self.restaboton = ctk.CTkButton(self, text="Restar", command=lambda: self.operar("restar"))
        self.restaboton.grid(row=1, column=1, padx=10, pady=10)

        self.multiboton = ctk.CTkButton(self, text="Multiplicar", command=lambda: self.operar("multiplicar"))
        self.multiboton.grid(row=1, column=2, padx=10, pady=10)

        self.divboton = ctk.CTkButton(self, text="Dividir", command=lambda: self.operar("dividir"))   
        self.divboton.grid(row=1, column=3, padx=10, pady=10) 

    def operar(self, operacion):
        try:
            # Obtener los números ingresados
            num1 = float(self.caja1.get())
            num2 = float(self.caja2.get())

            # Realizar la operación
            if operacion == "sumar":
                resultado = num1 + num2
            elif operacion == "restar":
                resultado = num1 - num2
            elif operacion == "multiplicar":
                resultado = num1 * num2
            elif operacion == "dividir":
                if num2 == 0:
                    raise ZeroDivisionError  
                resultado = num1 / num2

            # Mostrar el resultado
            self.resultado.configure(state='normal')
            self.resultado.delete(0, tk.END)
            self.resultado.insert(0, str(resultado))
            self.resultado.configure(state='readonly')

        except ZeroDivisionError:
            tk_messagebox.showerror("Error", "No se puede dividir por cero.")
        except ValueError:
            tk_messagebox.showerror("Error", "Ingrese números válidos.")

if __name__ == "__main__":
    app = App()
    app.mainloop()
