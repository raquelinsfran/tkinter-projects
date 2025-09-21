import tkinter as tk
from tkinter import ttk, messagebox
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Numeric
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from sqlalchemy.exc import IntegrityError

# Configuración de la base de datos
Base = declarative_base()

class Marca(Base):
    __tablename__ = 'marcas'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), unique=True)
    modelos = relationship("ModeloCalzado", back_populates="marca")

class TipoModelo(Base):
    __tablename__ = 'tipos_modelo'
    id = Column(Integer, primary_key=True)
    descripcion = Column(String(50), unique=True)
    modelos = relationship("ModeloCalzado", back_populates="tipo")

class ModeloCalzado(Base):
    __tablename__ = 'modelos_calzado'
    id = Column(Integer, primary_key=True)
    codigo = Column(String(20), unique=True)
    nombre_modelo = Column(String(50))
    marca_id = Column(Integer, ForeignKey('marcas.id'))
    tipo_modelo_id = Column(Integer, ForeignKey('tipos_modelo.id'))
    
    marca = relationship("Marca", back_populates="modelos")
    tipo = relationship("TipoModelo", back_populates="modelos")
    stock = relationship("StockCalzado", back_populates="modelo")

class Color(Base):
    __tablename__ = 'colores'
    id = Column(Integer, primary_key=True)
    nombre_color = Column(String(50), unique=True)
    stock = relationship("StockCalzado", back_populates="color")

class Calce(Base):
    __tablename__ = 'calces'
    id = Column(Integer, primary_key=True)
    talle = Column(String(10), unique=True)
    stock = relationship("StockCalzado", back_populates="calce")

class StockCalzado(Base):
    __tablename__ = 'stock_calzado'
    id = Column(Integer, primary_key=True)
    modelo_id = Column(Integer, ForeignKey('modelos_calzado.id'))
    color_id = Column(Integer, ForeignKey('colores.id'))
    calce_id = Column(Integer, ForeignKey('calces.id'))
    cantidad = Column(Integer)
    precio = Column(Numeric(10, 2))
    
    modelo = relationship("ModeloCalzado", back_populates="stock")
    color = relationship("Color", back_populates="stock")
    calce = relationship("Calce", back_populates="stock")

# Configuración de la conexión
engine = create_engine('sqlite:///zapateria.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

class ABMZapateria:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Zapatería")
        self.root.geometry("1100x750")
        
        self.crear_interfaz()
        self.cargar_datos_iniciales()
        self.actualizar_todo()
        
    def crear_interfaz(self):
        # Notebook principal
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Pestañas
        self.crear_pestana_busqueda()
        self.crear_pestana_marcas()
        self.crear_pestana_modelos()
        self.crear_pestana_colores()
        self.crear_pestana_calces()
        self.crear_pestana_stock()
    
    def cargar_datos_iniciales(self):
        try:
            if not session.query(Marca).first():
                # Marcas
                marcas = [Marca(nombre=n) for n in ["Nike", "Adidas", "Puma"]]
                
                # Tipos
                tipos = [TipoModelo(descripcion=d) for d in ["Deportivo", "Urbano", "Formal"]]
                
                # Colores
                colores = [Color(nombre_color=c) for c in ["Negro", "Blanco", "Rojo", "Azul"]]
                
                # Calces
                calces = [Calce(talle=str(t)) for t in range(36, 45)]
                
                session.add_all(marcas + tipos + colores + calces)
                session.commit()
                
                # Modelos de ejemplo
                modelos = [
                    ModeloCalzado(
                        codigo="NK001",
                        nombre_modelo="Air Max",
                        marca=marcas[0],
                        tipo=tipos[0]
                    ),
                    ModeloCalzado(
                        codigo="AD002",
                        nombre_modelo="Superstar",
                        marca=marcas[1],
                        tipo=tipos[1]
                    )
                ]
                session.add_all(modelos)
                session.commit()
                
                # Stock inicial
                session.add_all([
                    StockCalzado(
                        modelo=modelos[0],
                        color=colores[0],
                        calce=calces[2],
                        cantidad=10,
                        precio=120.50
                    ),
                    StockCalzado(
                        modelo=modelos[1],
                        color=colores[1],
                        calce=calces[3],
                        cantidad=5,
                        precio=95.00
                    )
                ])
                session.commit()
        except Exception as e:
            session.rollback()
            messagebox.showerror("Error", f"Error al cargar datos iniciales: {str(e)}")
    
    # ========== PESTAÑA DE BÚSQUEDA ==========
    def crear_pestana_busqueda(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Buscar Stock")
        
        # Filtros
        filtro_frame = ttk.Frame(frame)
        filtro_frame.pack(fill='x', padx=10, pady=10)
        
        self.filtros = {
            'marca': ttk.Combobox(filtro_frame, state='readonly'),
            'modelo': ttk.Combobox(filtro_frame, state='readonly'),
            'color': ttk.Combobox(filtro_frame, state='readonly'),
            'calce': ttk.Combobox(filtro_frame, state='readonly')
        }
        
        for i, (texto, combo) in enumerate(zip(["Marca:", "Modelo:", "Color:", "Talle:"], self.filtros.values())):
            ttk.Label(filtro_frame, text=texto).grid(row=0, column=i*2, padx=5, pady=5)
            combo.grid(row=0, column=i*2+1, padx=5, pady=5, sticky='ew')
            filtro_frame.grid_columnconfigure(i*2+1, weight=1)
        
        ttk.Button(filtro_frame, text="Buscar", command=self.actualizar_busqueda).grid(
            row=1, column=0, columnspan=8, pady=10)
        
        # Resultados
        columns = ("ID", "Código", "Modelo", "Marca", "Tipo", "Color", "Talle", "Cantidad", "Precio")
        self.tree_busqueda = ttk.Treeview(frame, columns=columns, show='headings')
        
        for col in columns:
            self.tree_busqueda.heading(col, text=col)
            self.tree_busqueda.column(col, width=80, anchor='center')
        
        self.tree_busqueda.column("Modelo", width=120)
        self.tree_busqueda.column("Marca", width=100)
        
        scroll = ttk.Scrollbar(frame, orient='vertical', command=self.tree_busqueda.yview)
        self.tree_busqueda.configure(yscrollcommand=scroll.set)
        
        self.tree_busqueda.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scroll.pack(side='right', fill='y')
    
    # ========== PESTAÑA DE MARCAS ==========
    def crear_pestana_marcas(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Marcas")
        
        # Formulario
        form_frame = ttk.Frame(frame)
        form_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(form_frame, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.entry_marca = ttk.Entry(form_frame)
        self.entry_marca.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        ttk.Button(btn_frame, text="Agregar", command=self.agregar_marca).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Editar", command=self.editar_marca).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_marca).pack(side='left', padx=5)
        
        # Lista
        self.tree_marcas = ttk.Treeview(frame, columns=("ID", "Nombre"), show='headings')
        self.tree_marcas.heading("ID", text="ID")
        self.tree_marcas.heading("Nombre", text="Nombre")
        self.tree_marcas.column("ID", width=50, anchor='center')
        self.tree_marcas.column("Nombre", width=200)
        
        scroll = ttk.Scrollbar(frame, orient='vertical', command=self.tree_marcas.yview)
        self.tree_marcas.configure(yscrollcommand=scroll.set)
        
        self.tree_marcas.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scroll.pack(side='right', fill='y')
        
        self.tree_marcas.bind('<<TreeviewSelect>>', self.cargar_marca_seleccionada)
    
    def agregar_marca(self):
        nombre = self.entry_marca.get().strip()
        if not nombre:
            messagebox.showerror("Error", "Ingrese un nombre para la marca")
            return
        
        try:
            marca = Marca(nombre=nombre)
            session.add(marca)
            session.commit()
            self.actualizar_marcas()
            self.entry_marca.delete(0, tk.END)
            messagebox.showinfo("Éxito", "Marca agregada correctamente")
        except IntegrityError:
            session.rollback()
            messagebox.showerror("Error", "La marca ya existe")
    
    def editar_marca(self):
        seleccion = self.tree_marcas.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione una marca para editar")
            return
        
        nuevo_nombre = self.entry_marca.get().strip()
        if not nuevo_nombre:
            messagebox.showerror("Error", "Ingrese un nuevo nombre para la marca")
            return
        
        marca_id = self.tree_marcas.item(seleccion[0])['values'][0]
        
        try:
            marca = session.query(Marca).get(marca_id)
            marca.nombre = nuevo_nombre
            session.commit()
            self.actualizar_marcas()
            messagebox.showinfo("Éxito", "Marca actualizada correctamente")
        except IntegrityError:
            session.rollback()
            messagebox.showerror("Error", "El nombre de marca ya existe")
    
    def eliminar_marca(self):
        seleccion = self.tree_marcas.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione una marca para eliminar")
            return
        
        marca_id = self.tree_marcas.item(seleccion[0])['values'][0]
        
        try:
            marca = session.query(Marca).get(marca_id)
            session.delete(marca)
            session.commit()
            self.actualizar_marcas()
            self.entry_marca.delete(0, tk.END)
            messagebox.showinfo("Éxito", "Marca eliminada correctamente")
        except:
            session.rollback()
            messagebox.showerror("Error", "No se puede eliminar la marca porque tiene modelos asociados")
    
    def cargar_marca_seleccionada(self, event):
        seleccion = self.tree_marcas.selection()
        if seleccion:
            self.entry_marca.delete(0, tk.END)
            self.entry_marca.insert(0, self.tree_marcas.item(seleccion[0])['values'][1])
    
    # ========== PESTAÑAS SIMILARES PARA MODELOS, COLORES, CALCES Y STOCK ==========
    # (Implementar siguiendo el mismo patrón que para Marcas)
    
    def crear_pestana_modelos(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Modelos")

        form_frame = ttk.Frame(frame)
        form_frame.pack(fill='x', padx=10, pady=10)

        # Código
        ttk.Label(form_frame, text="Código:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.entry_codigo = ttk.Entry(form_frame)
        self.entry_codigo.grid(row=0, column=1, padx=5, pady=5, sticky='ew')

        # Nombre del modelo
        ttk.Label(form_frame, text="Nombre:").grid(row=0, column=2, padx=5, pady=5, sticky='e')
        self.entry_nombre_modelo = ttk.Entry(form_frame)
        self.entry_nombre_modelo.grid(row=0, column=3, padx=5, pady=5, sticky='ew')

        # Marca
        ttk.Label(form_frame, text="Marca:").grid(row=1, column=0, padx=5, pady=5, sticky='e')
        self.combo_marca_modelo = ttk.Combobox(form_frame, state='readonly')
        self.combo_marca_modelo.grid(row=1, column=1, padx=5, pady=5, sticky='ew')

        # Tipo
        ttk.Label(form_frame, text="Tipo:").grid(row=1, column=2, padx=5, pady=5, sticky='e')
        self.combo_tipo_modelo = ttk.Combobox(form_frame, state='readonly')
        self.combo_tipo_modelo.grid(row=1, column=3, padx=5, pady=5, sticky='ew')

        form_frame.grid_columnconfigure(1, weight=1)
        form_frame.grid_columnconfigure(3, weight=1)

        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=2, column=0, columnspan=4, pady=10)

        ttk.Button(btn_frame, text="Agregar", command=self.agregar_modelo).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Editar", command=self.editar_modelo).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Eliminar", command=self.eliminar_modelo).pack(side='left', padx=5)

        self.tree_modelos = ttk.Treeview(frame, columns=("ID", "Código", "Nombre", "Marca", "Tipo"), show='headings')
        for col in ("ID", "Código", "Nombre", "Marca", "Tipo"):
            self.tree_modelos.heading(col, text=col)
            self.tree_modelos.column(col, width=100, anchor='center')
        self.tree_modelos.column("Nombre", width=150)

        scroll = ttk.Scrollbar(frame, orient='vertical', command=self.tree_modelos.yview)
        self.tree_modelos.configure(yscrollcommand=scroll.set)

        self.tree_modelos.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scroll.pack(side='right', fill='y')

        self.tree_modelos.bind('<<TreeviewSelect>>', self.cargar_modelo_seleccionado)
        self.actualizar_modelos()

    def actualizar_modelos(self):
        self.tree_modelos.delete(*self.tree_modelos.get_children())
        modelos = session.query(ModeloCalzado).all()
        for m in modelos:
            self.tree_modelos.insert('', 'end', values=(
                m.id, m.codigo, m.nombre_modelo, m.marca.nombre, m.tipo.descripcion
            ))

        # Actualizar combobox de marcas y tipos
        marcas = session.query(Marca).all()
        self.combo_marca_modelo['values'] = [m.nombre for m in marcas]
        self.marcas_dict = {m.nombre: m for m in marcas}

        tipos = session.query(TipoModelo).all()
        self.combo_tipo_modelo['values'] = [t.descripcion for t in tipos]
        self.tipos_dict = {t.descripcion: t for t in tipos}

    def agregar_modelo(self):
        codigo = self.entry_codigo.get().strip()
        nombre = self.entry_nombre_modelo.get().strip()
        marca = self.combo_marca_modelo.get()
        tipo = self.combo_tipo_modelo.get()

        if not all([codigo, nombre, marca, tipo]):
            messagebox.showerror("Error", "Complete todos los campos")
            return

        try:
            nuevo = ModeloCalzado(
                codigo=codigo,
                nombre_modelo=nombre,
                marca=self.marcas_dict[marca],
                tipo=self.tipos_dict[tipo]
            )
            session.add(nuevo)
            session.commit()
            self.actualizar_modelos()
            self.entry_codigo.delete(0, tk.END)
            self.entry_nombre_modelo.delete(0, tk.END)
            messagebox.showinfo("Éxito", "Modelo agregado correctamente")
        except IntegrityError:
            session.rollback()
            messagebox.showerror("Error", "El código del modelo ya existe")

    def cargar_modelo_seleccionado(self, event):
        seleccion = self.tree_modelos.selection()
        if seleccion:
            item = self.tree_modelos.item(seleccion[0])['values']
            self.entry_codigo.delete(0, tk.END)
            self.entry_codigo.insert(0, item[1])
            self.entry_nombre_modelo.delete(0, tk.END)
            self.entry_nombre_modelo.insert(0, item[2])
            self.combo_marca_modelo.set(item[3])
            self.combo_tipo_modelo.set(item[4])

    def editar_modelo(self):
        seleccion = self.tree_modelos.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione un modelo para editar")
            return

        item_id = self.tree_modelos.item(seleccion[0])['values'][0]
        codigo = self.entry_codigo.get().strip()
        nombre = self.entry_nombre_modelo.get().strip()
        marca = self.combo_marca_modelo.get()
        tipo = self.combo_tipo_modelo.get()

        if not all([codigo, nombre, marca, tipo]):
            messagebox.showerror("Error", "Complete todos los campos")
            return

        try:
            modelo = session.query(ModeloCalzado).get(item_id)
            modelo.codigo = codigo
            modelo.nombre_modelo = nombre
            modelo.marca = self.marcas_dict[marca]
            modelo.tipo = self.tipos_dict[tipo]
            session.commit()
            self.actualizar_modelos()
            messagebox.showinfo("Éxito", "Modelo actualizado correctamente")
        except IntegrityError:
            session.rollback()
            messagebox.showerror("Error", "El código ya está en uso")

    def eliminar_modelo(self):
        seleccion = self.tree_modelos.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione un modelo para eliminar")
            return

        modelo_id = self.tree_modelos.item(seleccion[0])['values'][0]

        try:
            modelo = session.query(ModeloCalzado).get(modelo_id)
            session.delete(modelo)
            session.commit()
            self.actualizar_modelos()
            self.entry_codigo.delete(0, tk.END)
            self.entry_nombre_modelo.delete(0, tk.END)
            messagebox.showinfo("Éxito", "Modelo eliminado correctamente")
        except:
            session.rollback()
            messagebox.showerror("Error", "No se puede eliminar el modelo. Puede estar en uso.")

    def crear_pestana_colores(self):
        # Implementar similar a marcas
        pass
    
    def crear_pestana_calces(self):
        # Implementar similar a marcas
        pass
    
    def crear_pestana_stock(self):
        # Implementar con campos para modelo, color, calce, cantidad, precio
        pass
    
    # ========== FUNCIONES DE ACTUALIZACIÓN ==========
    def actualizar_todo(self):
        self.actualizar_comboboxes()
        self.actualizar_busqueda()
        self.actualizar_marcas()
        # Agregar actualizaciones para otras pestañas
    
    def actualizar_comboboxes(self):
        self.filtros['marca']['values'] = [m.nombre for m in session.query(Marca).all()]
        self.filtros['modelo']['values'] = [m.nombre_modelo for m in session.query(ModeloCalzado).all()]
        self.filtros['color']['values'] = [c.nombre_color for c in session.query(Color).all()]
        self.filtros['calce']['values'] = [c.talle for c in session.query(Calce).all()]
    
    def actualizar_busqueda(self):
        try:
            self.tree_busqueda.delete(*self.tree_busqueda.get_children())
            
            query = session.query(StockCalzado).join(
                StockCalzado.modelo
            ).join(
                StockCalzado.color
            ).join(
                StockCalzado.calce
            ).join(
                ModeloCalzado.marca
            ).join(
                ModeloCalzado.tipo
            )
            
            # Aplicar filtros
            if self.filtros['marca'].get():
                query = query.filter(Marca.nombre == self.filtros['marca'].get())
            if self.filtros['modelo'].get():
                query = query.filter(ModeloCalzado.nombre_modelo == self.filtros['modelo'].get())
            if self.filtros['color'].get():
                query = query.filter(Color.nombre_color == self.filtros['color'].get())
            if self.filtros['calce'].get():
                query = query.filter(Calce.talle == self.filtros['calce'].get())
            
            for item in query.all():
                self.tree_busqueda.insert("", "end", values=(
                    item.id,
                    item.modelo.codigo,
                    item.modelo.nombre_modelo,
                    item.modelo.marca.nombre,
                    item.modelo.tipo.descripcion,
                    item.color.nombre_color,
                    item.calce.talle,
                    item.cantidad,
                    f"${item.precio:.2f}" if item.precio else "N/A"
                ))
        except Exception as e:
            messagebox.showerror("Error", f"Error al actualizar búsqueda: {str(e)}")
    
    def actualizar_marcas(self):
        self.tree_marcas.delete(*self.tree_marcas.get_children())
        for marca in session.query(Marca).order_by(Marca.nombre).all():
            self.tree_marcas.insert("", "end", values=(marca.id, marca.nombre))

# Ejecutar aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = ABMZapateria(root)
    root.mainloop()