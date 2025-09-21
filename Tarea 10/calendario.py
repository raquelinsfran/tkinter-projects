import tkinter as tk
from tkcalendar import Calendar
from tkinter import messagebox

# Lista para almacenar las citas
appointments = []

class AppointmentManager(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestión de Citas")
        self.geometry("600x650")  # Tamaño de la ventana ajustado
        self.config(bg="#f4f4f9")  # Fondo color suave
        
        # Establecer una fuente bonita
        self.title_font = ("Helvetica", 12, "bold")
        self.label_font = ("Arial", 10)

        # Crear calendario
        self.cal = Calendar(self, selectmode='day', date_pattern='dd-mm-y', background="skyblue", foreground="black", font="Arial 10 bold")
        self.cal.grid(row=0, column=0, columnspan=2, pady=20, padx=20)  # Usamos grid

        # Etiqueta y campo de entrada para el título de la cita
        self.title_label = tk.Label(self, text="Título de la Cita:", font=self.label_font, bg="#f4f4f9")
        self.title_label.grid(row=1, column=0, pady=5, padx=10, sticky="e")

        self.title_entry = tk.Entry(self, font="Arial 10", width=40)
        self.title_entry.grid(row=1, column=1, pady=5, padx=10)

        # Botón para agregar la cita
        self.add_button = tk.Button(self, text="Agregar Cita", font=self.title_font, command=self.add_appointment, bg="lightgreen", width=20)
        self.add_button.grid(row=2, column=0, columnspan=2, pady=10)

        # Lista para mostrar las citas programadas
        self.appointments_label = tk.Label(self, text="Citas Programadas:", font=self.label_font, bg="#f4f4f9")
        self.appointments_label.grid(row=3, column=0, columnspan=2, pady=5)

        self.listbox = tk.Listbox(self, width=70, height=10, font="Arial 10", selectmode=tk.SINGLE)
        self.listbox.grid(row=4, column=0, columnspan=2, pady=10, padx=20)

        # Botón para eliminar una cita seleccionada
        self.delete_button = tk.Button(self, text="Eliminar Cita", font=self.title_font, command=self.delete_appointment, bg="salmon", width=20)
        self.delete_button.grid(row=5, column=0, columnspan=2, pady=10)

    # Función para agregar una cita
    def add_appointment(self):
        selected_date = self.cal.get_date()
        appointment_title = self.title_entry.get()

        if appointment_title:
            # Agregar la cita a la lista
            appointments.append((selected_date, appointment_title))
            self.update_appointments_list()
            self.title_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Advertencia", "Por favor, complete todos los campos.")

    # Función para actualizar la lista de citas mostrada
    def update_appointments_list(self):
        # Limpiar la lista actual
        self.listbox.delete(0, tk.END)

        # Agregar las citas a la lista
        for appointment in appointments:
            self.listbox.insert(tk.END, f"{appointment[0]} - {appointment[1]}")

    # Función para eliminar una cita seleccionada
    def delete_appointment(self):
        try:
            selected = self.listbox.curselection()
            if selected:
                appointments.pop(selected[0])  # Eliminar la cita de la lista
                self.update_appointments_list()
            else:
                messagebox.showwarning("Advertencia", "Seleccione una cita para eliminar.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

# Ejecutar la aplicación
if __name__ == "__main__":
    app = AppointmentManager()
    app.mainloop()
