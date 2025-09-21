import tkinter as tk
import customtkinter as ctk
from datetime import datetime, timedelta
import tkinter.messagebox as tk_messagebox

class EdadApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora de Edad")

        # Etiquetas y cajas de entrada
        ctk.CTkLabel(self, text="Día de nacimiento:").grid(row=0, column=0, padx=10, pady=5)
        self.dia_entry = ctk.CTkEntry(self, width=100)
        self.dia_entry.grid(row=0, column=1, padx=10, pady=5)

        ctk.CTkLabel(self, text="Mes de nacimiento:").grid(row=1, column=0, padx=10, pady=5)
        self.mes_entry = ctk.CTkEntry(self, width=100)
        self.mes_entry.grid(row=1, column=1, padx=10, pady=5)

        ctk.CTkLabel(self, text="Año de nacimiento:").grid(row=2, column=0, padx=10, pady=5)
        self.anio_entry = ctk.CTkEntry(self, width=100)
        self.anio_entry.grid(row=2, column=1, padx=10, pady=5)

        # Botón para calcular
        self.calcular_btn = ctk.CTkButton(self, text="Calcular Edad", command=self.calcular_edad)
        self.calcular_btn.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

        # Etiqueta para mostrar el resultado
        self.resultado_label = ctk.CTkLabel(self, text="", wraplength=300)
        self.resultado_label.grid(row=4, column=0, columnspan=2, padx=10, pady=5)

        # Etiqueta para mostrar la fecha y hora actual
        self.fecha_actual_label = ctk.CTkLabel(self, text="")
        self.fecha_actual_label.grid(row=5, column=0, columnspan=2, padx=10, pady=5)
        self.actualizar_fecha_hora()

    def actualizar_fecha_hora(self):
        now = datetime.now()
        fecha_hora_actual = now.strftime("Fecha y hora actual: %d/%m/%Y %H:%M:%S")
        self.fecha_actual_label.configure(text=fecha_hora_actual)
        self.after(1000, self.actualizar_fecha_hora)  

    def calcular_edad(self):
        try:
            dia = int(self.dia_entry.get())
            mes = int(self.mes_entry.get())
            anio = int(self.anio_entry.get())

            today = datetime.now()
            nacimiento = datetime(anio, mes, dia)

            if today.day == dia and today.month == mes:
                tk_messagebox.showinfo("Hoy es tu cumple!", "¡Feliz cumpleaños! 🎉🥳")

            # Fecha en la que la persona cumpliría 18 años
            fecha_mayoria = datetime(anio + 18, mes, dia)

            edad = today.year - nacimiento.year
            if (today.month, today.day) < (nacimiento.month, nacimiento.day):
                edad -= 1  # Aún no ha cumplido años

            if edad >= 18:
                self.resultado_label.configure(
                    text=f"Es mayor de edad ({edad} años). Cumplió la mayoría el {fecha_mayoria.strftime('%d/%m/%Y')}.",
                    fg_color="green",
                    wraplength=500
                )
            else:
                # Cálculo de cuánto falta exactamente para los 18
                diferencia = fecha_mayoria - today
                años_faltantes = fecha_mayoria.year - today.year
                meses_faltantes = (fecha_mayoria.month - today.month) % 12
                dias_faltantes = (fecha_mayoria - today).days

                if dias_faltantes > 365:
                    motivo = "por el año"
                elif meses_faltantes > 0:
                    motivo = "por el mes"
                else:
                    motivo = "por el día"

                self.resultado_label.configure(
                    text=f"Es menor de edad ({edad} años). Motivo: {motivo}.  Le faltan {años_faltantes} años, {meses_faltantes} meses y {dias_faltantes % 30} días para ser mayor.",
                    fg_color="red",
                    wraplength=600
                )

        except ValueError:
            tk_messagebox.showerror("Error", "Ingrese valores numéricos válidos.")

if __name__ == "__main__":
    app = EdadApp()
    app.mainloop()
