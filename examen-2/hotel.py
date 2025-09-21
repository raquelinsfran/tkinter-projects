import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import Menu
from tkinter.ttk import Combobox
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from PIL import Image, ImageTk

# Configuración de la base de datos
engine = create_engine('mysql+pymysql://root:@localhost/hotel', echo=True)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# Modelos de Base de Datos
class Habitacion(Base):
    __tablename__ = 'habitaciones'
    id = Column(Integer, primary_key=True)
    numero = Column(Integer)
    tipo = Column(String(20))
    costo = Column(Float)
    dias_estadia = Column(Integer)
    forma_pago = Column(String(20))
    descuento = Column(Float)
    total = Column(Float)

Base.metadata.create_all(engine)

# Insertar datos iniciales en la tabla de referencias si no existen
if not session.query(Habitacion).first():
    session.add_all([
        Habitacion(numero=101, tipo="Simple", costo=50000, dias_estadia=0, forma_pago="Contado", descuento=0, total=0),
        Habitacion(numero=102, tipo="Doble", costo=80000, dias_estadia=0, forma_pago="Contado", descuento=0, total=0),
        Habitacion(numero=103, tipo="Triple", costo=120000, dias_estadia=0, forma_pago="Contado", descuento=0, total=0),
        Habitacion(numero=104, tipo="Cuádruple", costo=150000, dias_estadia=0, forma_pago="Contado", descuento=0, total=0)
    ])
    session.commit()

# Función para cargar la imagen de fondo en el menú
def cargar_imagen_fondo():
    canvas = tk.Canvas(root, height=300, width=850)
    canvas.grid(row=0, column=0, columnspan=2)

    # Cargar la imagen
    img = Image.open("fondo.jpg")  # Asegúrate de tener una imagen llamada 'fondo.jpg'
    img = img.resize((850, 300), Image.Resampling.LANCZOS)  # Cambiado a LANCZOS
    photo = ImageTk.PhotoImage(img)

    canvas.create_image(0, 0, image=photo, anchor="nw")
    canvas.image = photo 

# Crear la ventana principal de la aplicación
root = tk.Tk()
root.title("Sistema de Gestión de Habitaciones")
root.geometry("850x600")

# Crear barra de menú
menubar = Menu(root)
root.config(menu=menubar)

# Menú de opciones
menu_opciones = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Opciones", menu=menu_opciones)
menu_opciones.add_command(label="ABM Costos", command=lambda: messagebox.showinfo("Función", "ABM Costos"))
menu_opciones.add_command(label="Resumen", command=lambda: messagebox.showinfo("Función", "Ver Resumen"))

# Crear las vistas
def formulario_habitacion():
    tab = ttk.Frame(root)
    tab.grid(row=1, column=0, padx=10, pady=10)

    ttk.Label(tab, text="Número de habitación:").grid(row=0, column=0)
    numero_habitacion = ttk.Entry(tab)
    numero_habitacion.grid(row=0, column=1)

    ttk.Label(tab, text="Tipo de habitación:").grid(row=1, column=0)
    tipo_habitacion = Combobox(tab, values=["Simple", "Doble", "Triple", "Cuádruple"])
    tipo_habitacion.grid(row=1, column=1)

    ttk.Label(tab, text="Días de estadía:").grid(row=2, column=0)
    dias_estadia = ttk.Entry(tab)
    dias_estadia.grid(row=2, column=1)

    ttk.Label(tab, text="Forma de pago:").grid(row=3, column=0)
    forma_pago = Combobox(tab, values=["Contado", "Crédito"])
    forma_pago.grid(row=3, column=1)

    def calcular_total():
        tipo = tipo_habitacion.get()
        dias = int(dias_estadia.get())
        forma_pago_val = forma_pago.get()

        if tipo == "Simple":
            costo_base = 50000
        elif tipo == "Doble":
            costo_base = 80000
        elif tipo == "Triple":
            costo_base = 120000
        else:
            costo_base = 150000

        total = costo_base * dias

        # Aplicar descuento
        if forma_pago_val == "Crédito":
            descuento = total * 0.05
        else:
            descuento = total * 0.10

        # Descuento adicional si estadía es mayor a 10 días
        if dias > 10:
            descuento += total * 0.02

        total_final = total - descuento

        messagebox.showinfo("Total", f"Total a pagar: {total_final} Gs")
        
        # Guardar en la base de datos
        session.add(Habitacion(numero=numero_habitacion.get(), tipo=tipo, costo=costo_base, dias_estadia=dias, forma_pago=forma_pago_val, descuento=descuento, total=total_final))
        session.commit()

    ttk.Button(tab, text="Calcular y Guardar", command=calcular_total).grid(row=4, column=0, columnspan=2, pady=20)

# Funciones para resumen
def ver_resumen():
    total_registros = session.query(Habitacion).count()
    total_descuentos = sum(h.descuento for h in session.query(Habitacion).all())
    total_ingresos = sum(h.total for h in session.query(Habitacion).all())

    resumen = f"Total de habitaciones registradas: {total_registros}\n"
    resumen += f"Total en descuentos otorgados: {total_descuentos}\n"
    resumen += f"Ingresos totales: {total_ingresos}"

    messagebox.showinfo("Resumen General", resumen)

# Llamar la función para cargar la imagen de fondo
cargar_imagen_fondo()

# Crear las vistas de formulario y resumen
formulario_habitacion()
ver_resumen_button = ttk.Button(root, text="Ver Resumen", command=ver_resumen)
ver_resumen_button.grid(row=2, column=0, padx=10, pady=10)

# Ejecutar la interfaz gráfica
root.mainloop()
