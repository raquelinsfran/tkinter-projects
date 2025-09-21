import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Date, func
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# Configuración SQLAlchemy
Base = declarative_base()
engine = create_engine('sqlite:///carniceria.db')
Session = sessionmaker(bind=engine)
session = Session()

# ---- MODELOS ----

class ProductoCarne(Base):
    __tablename__ = 'productos_carne'
    id = Column(Integer, primary_key=True)
    tipo_corte = Column(String)
    forma = Column(String)

    compras = relationship("Compra", back_populates="producto")
    ventas = relationship("Venta", back_populates="producto")

class Compra(Base):
    __tablename__ = 'compras'
    id = Column(Integer, primary_key=True)
    producto_id = Column(Integer, ForeignKey('productos_carne.id'))
    fecha = Column(Date)
    cantidad_kg = Column(Float)
    precio_compra_kg = Column(Float)

    producto = relationship("ProductoCarne", back_populates="compras")

class Venta(Base):
    __tablename__ = 'ventas'
    id = Column(Integer, primary_key=True)
    producto_id = Column(Integer, ForeignKey('productos_carne.id'))
    fecha = Column(Date)
    cantidad_kg = Column(Float)
    precio_venta_kg = Column(Float)

    producto = relationship("ProductoCarne", back_populates="ventas")

Base.metadata.create_all(engine)

# ---- FUNCIONES ----

def actualizar_listas():
    productos = session.query(ProductoCarne).all()
    opciones = [f"{p.tipo_corte} - {p.forma}" for p in productos]
    combo_producto_compra['values'] = opciones
    combo_producto_venta['values'] = opciones

def agregar_producto():
    tipo = entry_corte.get()
    forma = entry_forma.get()
    if tipo and forma:
        producto = ProductoCarne(tipo_corte=tipo, forma=forma)
        session.add(producto)
        session.commit()
        entry_corte.delete(0, tk.END)
        entry_forma.delete(0, tk.END)
        actualizar_listas()
        actualizar_tabla_stock()
        messagebox.showinfo("Éxito", "Producto agregado correctamente.")

def registrar_compra():
    producto_str = combo_producto_compra.get()
    if not producto_str:
        messagebox.showerror("Error", "Seleccione un producto.")
        return
    try:
        cantidad = float(entry_cantidad_compra.get())
        precio = float(entry_precio_compra.get())
    except ValueError:
        messagebox.showerror("Error", "Cantidad y precio deben ser numéricos.")
        return

    tipo, forma = producto_str.split(" - ")
    producto = session.query(ProductoCarne).filter_by(tipo_corte=tipo, forma=forma).first()
    compra = Compra(producto=producto, cantidad_kg=cantidad, precio_compra_kg=precio, fecha=datetime.now().date())
    session.add(compra)
    session.commit()
    entry_cantidad_compra.delete(0, tk.END)
    entry_precio_compra.delete(0, tk.END)
    actualizar_tabla_stock()
    messagebox.showinfo("Éxito", "Compra registrada.")

def registrar_venta():
    producto_str = combo_producto_venta.get()
    if not producto_str:
        messagebox.showerror("Error", "Seleccione un producto.")
        return
    try:
        cantidad = float(entry_cantidad_venta.get())
        precio = float(entry_precio_venta.get())
    except ValueError:
        messagebox.showerror("Error", "Cantidad y precio deben ser numéricos.")
        return

    tipo, forma = producto_str.split(" - ")
    producto = session.query(ProductoCarne).filter_by(tipo_corte=tipo, forma=forma).first()

    # Verifica si hay stock suficiente
    compras = session.query(func.sum(Compra.cantidad_kg)).filter_by(producto_id=producto.id).scalar() or 0
    ventas = session.query(func.sum(Venta.cantidad_kg)).filter_by(producto_id=producto.id).scalar() or 0
    stock_disponible = compras - ventas

    if cantidad > stock_disponible:
        messagebox.showerror("Error", f"No hay suficiente stock. Disponible: {stock_disponible:.2f} kg")
        return

    venta = Venta(producto=producto, cantidad_kg=cantidad, precio_venta_kg=precio, fecha=datetime.now().date())
    session.add(venta)
    session.commit()
    entry_cantidad_venta.delete(0, tk.END)
    entry_precio_venta.delete(0, tk.END)
    actualizar_tabla_stock()
    messagebox.showinfo("Éxito", "Venta registrada.")

def actualizar_tabla_stock(filtro=""):
    for row in tree.get_children():
        tree.delete(row)

    productos = session.query(ProductoCarne).all()
    for p in productos:
        if filtro.lower() not in f"{p.tipo_corte} {p.forma}".lower():
            continue

        total_compras = session.query(func.sum(Compra.cantidad_kg)).filter_by(producto_id=p.id).scalar() or 0
        total_ventas = session.query(func.sum(Venta.cantidad_kg)).filter_by(producto_id=p.id).scalar() or 0
        stock = total_compras - total_ventas

        tree.insert("", "end", values=(p.tipo_corte, p.forma, f"{stock:.2f}"))

def buscar_producto():
    filtro = entry_buscar.get()
    actualizar_tabla_stock(filtro)

# ---- INTERFAZ ----

root = tk.Tk()
root.title("Gestión de Carnicería")
root.geometry("800x600")

notebook = ttk.Notebook(root)
notebook.pack(padx=10, pady=10, fill='both', expand=True)

# --- TAB PRODUCTOS ---
frame_productos = ttk.Frame(notebook)
notebook.add(frame_productos, text="Productos")

ttk.Label(frame_productos, text="Tipo de Corte:").pack()
entry_corte = ttk.Entry(frame_productos)
entry_corte.pack()

ttk.Label(frame_productos, text="Forma (Entero, Picado, etc.):").pack()
entry_forma = ttk.Entry(frame_productos)
entry_forma.pack()

ttk.Button(frame_productos, text="Agregar Producto", command=agregar_producto).pack(pady=5)

# --- TAB COMPRAS ---
frame_compras = ttk.Frame(notebook)
notebook.add(frame_compras, text="Compras")

ttk.Label(frame_compras, text="Producto:").pack()
combo_producto_compra = ttk.Combobox(frame_compras, state='readonly')
combo_producto_compra.pack()

ttk.Label(frame_compras, text="Cantidad (kg):").pack()
entry_cantidad_compra = ttk.Entry(frame_compras)
entry_cantidad_compra.pack()

ttk.Label(frame_compras, text="Precio compra por kg:").pack()
entry_precio_compra = ttk.Entry(frame_compras)
entry_precio_compra.pack()

ttk.Button(frame_compras, text="Registrar Compra", command=registrar_compra).pack(pady=5)

# --- TAB VENTAS ---
frame_ventas = ttk.Frame(notebook)
notebook.add(frame_ventas, text="Ventas")

ttk.Label(frame_ventas, text="Producto:").pack()
combo_producto_venta = ttk.Combobox(frame_ventas, state='readonly')
combo_producto_venta.pack()

ttk.Label(frame_ventas, text="Cantidad (kg):").pack()
entry_cantidad_venta = ttk.Entry(frame_ventas)
entry_cantidad_venta.pack()

ttk.Label(frame_ventas, text="Precio venta por kg:").pack()
entry_precio_venta = ttk.Entry(frame_ventas)
entry_precio_venta.pack()

ttk.Button(frame_ventas, text="Registrar Venta", command=registrar_venta).pack(pady=5)

# --- TAB STOCK ---
frame_stock = ttk.Frame(notebook)
notebook.add(frame_stock, text="Stock disponible")

ttk.Label(frame_stock, text="Buscar Producto:").pack()
entry_buscar = ttk.Entry(frame_stock)
entry_buscar.pack()
ttk.Button(frame_stock, text="Buscar", command=buscar_producto).pack(pady=5)

tree = ttk.Treeview(frame_stock, columns=("tipo", "forma", "stock"), show="headings")
tree.heading("tipo", text="Tipo de Corte")
tree.heading("forma", text="Forma")
tree.heading("stock", text="Stock (kg)")
tree.pack(fill="both", expand=True)

# Inicializar
actualizar_listas()
actualizar_tabla_stock()

root.mainloop()
