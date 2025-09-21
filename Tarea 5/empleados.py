import tkinter as tk
import customtkinter as ctk
import tkinter.messagebox as tk_messagebox
import mysql.connector

class Empleados(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Registro de Empleados")
        self.geometry("450x250")

        # Conexión a la base de datos
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",  
            password="",  
            database="empleados"  
        )
        self.cursor = self.conn.cursor()

        # Entrada ID empleado
        ctk.CTkLabel(self, text="ID Empleado:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.id_entry = ctk.CTkEntry(self, width=120)
        self.id_entry.grid(row=0, column=1, padx=10, pady=5, columnspan=3, sticky="w")

        # Entrada de Nombre
        ctk.CTkLabel(self, text="Nombre:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.nombre_entry = ctk.CTkEntry(self, width=120)
        self.nombre_entry.grid(row=1, column=1, padx=10, pady=5, columnspan=3, sticky="w")

        # Entrada de Apellido
        ctk.CTkLabel(self, text="Apellido:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.apellido_entry = ctk.CTkEntry(self, width=120)
        self.apellido_entry.grid(row=2, column=1, padx=10, pady=5, columnspan=3, sticky="w")

        # Entrada de Edad
        ctk.CTkLabel(self, text="Edad:").grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.edad_entry = ctk.CTkEntry(self, width=120)
        self.edad_entry.grid(row=3, column=1, padx=10, pady=5, columnspan=3, sticky="w")

        # Entrada Género (M/F) con RadioButtons
        ctk.CTkLabel(self, text="Género:").grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.genero_var = tk.StringVar(value="M")
        tk.Radiobutton(self, text="M", variable=self.genero_var, value="M").grid(row=4, column=1, padx=5, pady=5)
        tk.Radiobutton(self, text="F", variable=self.genero_var, value="F").grid(row=4, column=2, padx=5, pady=5)

        # Botones de CRUD
        self.guardar_btn = ctk.CTkButton(self, text="Guardar", command=self.guardar)
        self.guardar_btn.grid(row=5, column=0, padx=5, pady=5)

        self.borrar_btn = ctk.CTkButton(self, text="Borrar", command=self.borrar)
        self.borrar_btn.grid(row=5, column=2, padx=5, pady=5)

        self.buscar_btn = ctk.CTkButton(self, text="Buscar", command=self.buscar)
        self.buscar_btn.grid(row=5, column=1, padx=5, pady=5)

    def guardar(self):
        try:
            id_empleado = self.id_entry.get().strip()  
            nombre = self.nombre_entry.get().strip()
            apellido = self.apellido_entry.get().strip()
            edad = self.edad_entry.get().strip()
            genero = self.genero_var.get()

            if not nombre or not apellido or not edad:
                tk_messagebox.showwarning("Aviso", "Todos los campos deben estar completos.")
                return

            edad = int(edad)  
        
            # Verificar si el ID ya existe en la base de datos
            if id_empleado:
                id_empleado = int(id_empleado)
                query = "SELECT * FROM empleados WHERE Id_Empleado = %s"
                self.cursor.execute(query, (id_empleado,))
                empleado = self.cursor.fetchone()

                if empleado:
                    # Si el ID existe, actualiza el registro
                    query = """UPDATE empleados SET Nombre_Empleado=%s, Apellido_Empleado=%s, 
                               Edad=%s, Genero=%s WHERE Id_Empleado=%s"""
                    self.cursor.execute(query, (nombre, apellido, edad, genero, id_empleado))
                    self.conn.commit()
                    tk_messagebox.showinfo("Éxito", "Empleado actualizado correctamente.")
                else:
                    # Si el ID no existe, inserta un nuevo empleado
                    query = "INSERT INTO empleados (Nombre_Empleado, Apellido_Empleado, Edad, Genero) VALUES (%s, %s, %s, %s)"
                    self.cursor.execute(query, (nombre, apellido, edad, genero))
                    self.conn.commit()
                    tk_messagebox.showinfo("Éxito", "Empleado agregado correctamente.")
            else:
                # Si no se proporciona ID, se inserta un nuevo empleado (ID autoincremental)
                query = "INSERT INTO empleados (Nombre_Empleado, Apellido_Empleado, Edad, Genero) VALUES (%s, %s, %s, %s)"
                self.cursor.execute(query, (nombre, apellido, edad, genero))
                self.conn.commit()
                tk_messagebox.showinfo("Éxito", "Empleado agregado correctamente.")

        except Exception as e:
            tk_messagebox.showerror("Error", str(e))


    def buscar(self):
        try:
            id_empleado = int(self.id_entry.get())
            query = "SELECT * FROM empleados WHERE Id_Empleado = %s"
            self.cursor.execute(query, (id_empleado,))
            empleado = self.cursor.fetchone()

            if empleado:
                self.nombre_entry.delete(0, tk.END)
                self.apellido_entry.delete(0, tk.END)
                self.edad_entry.delete(0, tk.END)

                self.nombre_entry.insert(0, empleado[1])
                self.apellido_entry.insert(0, empleado[2])
                self.edad_entry.insert(0, str(empleado[3]))
                self.genero_var.set(empleado[4])
            else:
                tk_messagebox.showinfo("Aviso", "Empleado no encontrado")

        except Exception as e:
            tk_messagebox.showerror("Error", str(e))

    def borrar(self):
        try:
            id_empleado = int(self.id_entry.get())
            query = "DELETE FROM empleados WHERE Id_Empleado = %s"
            self.cursor.execute(query, (id_empleado,))
            self.conn.commit()

            self.nombre_entry.delete(0, tk.END)
            self.apellido_entry.delete(0, tk.END)
            self.edad_entry.delete(0, tk.END)
            self.genero_var.set("M")

            tk_messagebox.showinfo("Éxito", "Empleado eliminado correctamente")
        except Exception as e:
            tk_messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    app = Empleados()
    app.mainloop()
