import tkinter as tk
from tkinter import ttk, messagebox
from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()

class Planeta(Base):
    __tablename__ = 'planetas'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(50))
    anio_descubrimiento = Column(Integer)

class PlanetaApp(tk.Tk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.title("Registro de Planetas")
        self.geometry("600x400")
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        # Conexión a la base de datos
        engine = create_engine('mysql+pymysql://root@localhost/ejemplo2')
        Base.metadata.create_all(engine)
        Session = sessionmaker(bind=engine)
        self.session = Session()

        # ----- Frame superior para inputs -----
        frame_inputs = tk.Frame(self)
        frame_inputs.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        frame_inputs.columnconfigure(1, weight=1)

        tk.Label(frame_inputs, text="Nombre del planeta:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.nombre_planeta = tk.Entry(frame_inputs)
        self.nombre_planeta.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        tk.Label(frame_inputs, text="Año de descubrimiento:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.anio_planeta = tk.Entry(frame_inputs)
        self.anio_planeta.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        # ----- Frame para botones -----
        frame_botones = tk.Frame(self)
        frame_botones.grid(row=1, column=0, sticky="ew", padx=10)
        frame_botones.columnconfigure((0, 1, 2), weight=1)

        self.agregar_btn = tk.Button(frame_botones, text="Agregar", command=self.agregar_planeta)
        self.agregar_btn.grid(row=0, column=0, padx=5, pady=5, sticky="ew")

        self.editar_btn = tk.Button(frame_botones, text="Editar", command=self.editar_planeta)
        self.editar_btn.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        self.borrar_btn = tk.Button(frame_botones, text="Borrar", command=self.borrar_planeta)
        self.borrar_btn.grid(row=0, column=2, padx=5, pady=5, sticky="ew")

        # ----- Tabla -----
        self.tabla_planetas = ttk.Treeview(self, columns=("ID", "Nombre", "Año"), show="headings")
        self.tabla_planetas.heading("ID", text="ID")
        self.tabla_planetas.heading("Nombre", text="Nombre del Planeta")
        self.tabla_planetas.heading("Año", text="Año de Descubrimiento")
        self.tabla_planetas.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)

        # Scroll para la tabla
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tabla_planetas.yview)
        self.tabla_planetas.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=2, column=1, sticky="ns")

        self.cargar_datos_desde_db()

        # ----- Tabla -----
        self.tabla_planetas = ttk.Treeview(self, columns=("ID", "Nombre", "Año"), show="headings")
        self.tabla_planetas.heading("ID", text="ID")
        self.tabla_planetas.heading("Nombre", text="Nombre del Planeta")
        self.tabla_planetas.heading("Año", text="Año de Descubrimiento")

        # Ajustes de columnas para mostrar el ID correctamente
        self.tabla_planetas.column("ID", width=50, anchor="center")
        self.tabla_planetas.column("Nombre", width=200, anchor="w")
        self.tabla_planetas.column("Año", width=150, anchor="center")

        self.tabla_planetas.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)


    def cargar_datos_desde_db(self):
        for fila in self.tabla_planetas.get_children():
            self.tabla_planetas.delete(fila)
        planetas = self.session.query(Planeta).all()
        for planeta in planetas:
            self.tabla_planetas.insert("", "end", values=(planeta.id, planeta.nombre, planeta.anio_descubrimiento))

    def agregar_planeta(self):
        nombre = self.nombre_planeta.get()
        anio = self.anio_planeta.get()
        if nombre and anio.isdigit():
            nuevo_planeta = Planeta(nombre=nombre, anio_descubrimiento=int(anio))
            self.session.add(nuevo_planeta)
            self.session.commit()
            self.tabla_planetas.insert("", "end", values=(nuevo_planeta.id, nombre, anio))
            self.nombre_planeta.delete(0, tk.END)
            self.anio_planeta.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Ingrese un nombre válido y un año numérico.")

    def editar_planeta(self):
        item = self.tabla_planetas.focus()
        if item:
            nombre_nuevo = self.nombre_planeta.get()
            anio_nuevo = self.anio_planeta.get()
            if nombre_nuevo and anio_nuevo.isdigit():
                id_planeta = self.tabla_planetas.item(item)['values'][0]
                planeta_editar = self.session.query(Planeta).filter_by(id=id_planeta).first()
                planeta_editar.nombre = nombre_nuevo
                planeta_editar.anio_descubrimiento = int(anio_nuevo)
                self.session.commit()
                self.tabla_planetas.item(item, values=(id_planeta, nombre_nuevo, anio_nuevo))
                self.nombre_planeta.delete(0, tk.END)
                self.anio_planeta.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Ingrese valores válidos para nombre y año.")
        else:
            messagebox.showerror("Error", "Seleccione un planeta para editar.")

    def borrar_planeta(self):
        item = self.tabla_planetas.focus()
        if item:
            id_planeta = self.tabla_planetas.item(item)['values'][0]
            planeta_borrar = self.session.query(Planeta).filter_by(id=id_planeta).first()
            self.session.delete(planeta_borrar)
            self.session.commit()
            self.tabla_planetas.delete(item)
        else:
            messagebox.showerror("Error", "Seleccione un planeta para borrar.")

if __name__ == "__main__":
    app = PlanetaApp()
    app.mainloop()
