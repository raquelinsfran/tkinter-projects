import tkinter as tk
from tkinter import ttk, messagebox
from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Configuración de SQLAlchemy ORM
Base = declarative_base()

class Ciudad(Base):
    __tablename__ = 'ciudades'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(20))


class CiudadApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestión de Ciudades")
        self.geometry("500x300")

        # 2. Conexión a la base de datos
        engine = create_engine('mysql+pymysql://root@localhost/ejemplo')
        Base.metadata.create_all(engine)  # Crea la tabla si no existe
        Session = sessionmaker(bind=engine)
        self.session = Session()

        # 3. Widgets de entrada
        self.nombre_ciudad = tk.Entry(self)
        self.nombre_ciudad.grid(row=0, column=0, sticky="ew", padx=10, pady=5)

        self.agregar_btn = tk.Button(self, text="Agregar", command=self.agregar_ciudad)
        self.agregar_btn.grid(row=0, column=1, padx=5, pady=5)

        self.editar_btn = tk.Button(self, text="Editar", command=self.editar_ciudad)
        self.editar_btn.grid(row=0, column=2, padx=5, pady=5)

        self.borrar_btn = tk.Button(self, text="Borrar", command=self.borrar_ciudad)
        self.borrar_btn.grid(row=0, column=3, padx=5, pady=5)

        # 4. Tabla con Treeview
        self.tabla_ciudades = ttk.Treeview(self, columns=("ID", "Nombre"), show="headings")
        self.tabla_ciudades.heading("ID", text="ID")
        self.tabla_ciudades.heading("Nombre", text="Nombre de la Ciudad")
        self.tabla_ciudades.grid(row=1, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

        # Habilitar que la tabla se expanda al redimensionar
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.cargar_datos_desde_db()

    def cargar_datos_desde_db(self):
        """Carga las ciudades de la base de datos en la tabla visual."""
        self.tabla_ciudades.delete(*self.tabla_ciudades.get_children())  # Limpia la tabla
        ciudades = self.session.query(Ciudad).all()
        for ciudad in ciudades:
            self.tabla_ciudades.insert("", "end", values=(ciudad.id, ciudad.nombre))

    def agregar_ciudad(self):
        """Agrega una nueva ciudad a la base de datos."""
        nombre = self.nombre_ciudad.get().strip()
        if nombre:
            nueva_ciudad = Ciudad(nombre=nombre)
            self.session.add(nueva_ciudad)
            self.session.commit()
            self.cargar_datos_desde_db()
            self.nombre_ciudad.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Ingrese un nombre de ciudad válido.")

    def editar_ciudad(self):
        """Edita el nombre de una ciudad seleccionada."""
        item_seleccionado = self.tabla_ciudades.focus()
        if item_seleccionado:
            nombre_nuevo = self.nombre_ciudad.get().strip()
            if nombre_nuevo:
                id_ciudad = self.tabla_ciudades.item(item_seleccionado)['values'][0]
                ciudad = self.session.query(Ciudad).filter_by(id=id_ciudad).first()
                ciudad.nombre = nombre_nuevo
                self.session.commit()
                self.cargar_datos_desde_db()
                self.nombre_ciudad.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Ingrese un nuevo nombre de ciudad.")
        else:
            messagebox.showerror("Error", "Seleccione una ciudad para editar.")

    def borrar_ciudad(self):
        """Borra una ciudad seleccionada de la base de datos."""
        item_seleccionado = self.tabla_ciudades.focus()
        if item_seleccionado:
            id_ciudad = self.tabla_ciudades.item(item_seleccionado)['values'][0]
            ciudad = self.session.query(Ciudad).filter_by(id=id_ciudad).first()
            self.session.delete(ciudad)
            self.session.commit()
            self.cargar_datos_desde_db()
        else:
            messagebox.showerror("Error", "Seleccione una ciudad para borrar.")


if __name__ == "__main__":
    app = CiudadApp()
    app.mainloop()
