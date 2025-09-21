from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, create_engine, Enum
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from tkcalendar import DateEntry
import enum
import shutil
import os
import subprocess
import datetime


# Configuración de estilos
def configurar_estilos():
    estilo = ttk.Style()
    estilo.theme_use('clam')
    
    # Paleta de colores profesional
    colores = {
        'fondo': '#FFFFFF',
        'primario': '#4CAF50',
        'secundario': '#607D8B',
        'texto': '#212121',
        'borde': '#BDBDBD'
    }
    
    estilo.configure('TFrame', background=colores['fondo'], relief='flat')
    estilo.configure('TLabel', background=colores['fondo'], foreground=colores['texto'], font=('Arial', 9))
    estilo.configure('TButton', font=('Arial', 9), padding=5, background=colores['primario'], foreground='white')
    estilo.map('TButton', background=[('active', colores['secundario'])])
    estilo.configure('Treeview', font=('Arial', 9), rowheight=25, fieldbackground=colores['fondo'], bordercolor=colores['borde'])
    estilo.configure('TCombobox', font=('Arial', 9))

# SQLAlchemy setup
Base = declarative_base()

class IVATipo(enum.Enum):
    EXENTO = 0
    IVA5 = 5
    IVA10 = 10

class Cliente(Base):
    __tablename__ = 'clientes'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100))
    ruc = Column(String(100), unique=True)
    telefono = Column(String(100))

class Producto(Base):
    __tablename__ = 'productos'
    id = Column(Integer, primary_key=True)
    descripcion = Column(String(100))
    precio_compra = Column(Float)
    precio_venta = Column(Float)
    iva = Column(Enum(IVATipo))
    stock = Column(Integer)

class Factura(Base):
    __tablename__ = 'facturas'
    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey('clientes.id'))
    fecha = Column(Date)
    forma_pago = Column(String(100))
    medio_pago = Column(String(100))
    descripcion = Column(String(100))
    cliente = relationship("Cliente")
    detalles = relationship("DetalleFactura", back_populates="factura")

class DetalleFactura(Base):
    __tablename__ = 'detalles_factura'
    id = Column(Integer, primary_key=True)
    factura_id = Column(Integer, ForeignKey('facturas.id'))
    producto_id = Column(Integer, ForeignKey('productos.id'))
    cantidad = Column(Integer)
    producto = relationship("Producto")
    factura = relationship("Factura", back_populates="detalles")

# Setup DB
engine = create_engine('mysql+pymysql://root:@localhost/facturacion', echo=True)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# Datos de prueba
if session.query(Cliente).count() == 0:
    session.add_all([
        Cliente(nombre="Ana Pérez", ruc="1234567-8"),
        Cliente(nombre="Carlos López", ruc="8765432-1"),
        Cliente(nombre="Marta Gómez", ruc="5566778-2")
    ])

if session.query(Producto).count() == 0:
    session.add_all([
        Producto(descripcion="Lapicera Azul", precio_compra=1000, precio_venta=1500, iva=IVATipo.IVA10, stock=100),
        Producto(descripcion="Cuaderno A4", precio_compra=5000, precio_venta=7500, iva=IVATipo.IVA5, stock=50),
        Producto(descripcion="Libro Contable", precio_compra=12000, precio_venta=15000, iva=IVATipo.EXENTO, stock=30)
    ])
session.commit()

class FacturaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Facturación")
        configurar_estilos()
        
        self.clientes = session.query(Cliente).all()
        self.productos = session.query(Producto).all()
        self.factura_productos = []

        self.crear_interfaz()
        self.actualizar_totales()

        backup_btn = ttk.Button(root, text="Hacer Backup", command=self.hacer_backup)
        backup_btn.pack(pady=5)  # O .grid() si estás usando grid


    def hacer_backup(self):
        usuario = "root"  # Cambia si tu usuario no es root
        contraseña = ""   # Coloca tu contraseña si tienes
        nombre_bd = "facturacion"  # Cambia por el nombre real
        fecha = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        nombre_backup = f"backup_facturas_{fecha}.sql"

        comando = f"mysqldump -u {usuario} -p{contraseña} {nombre_bd} > {nombre_backup}"

        try:
            subprocess.run(comando, shell=True, check=True)
            messagebox.showinfo("Backup creado", f"Backup guardado como {nombre_backup}")
        except subprocess.CalledProcessError as e:
            messagebox.showerror("Error", f"No se pudo crear el backup:\n{e}")


    def crear_interfaz(self):
        main_frame = ttk.Frame(self.root, style='TFrame')
        main_frame.pack(padx=10, pady=10, fill='both', expand=True)

        # Sección superior - Datos principales
        frame_superior = ttk.Frame(main_frame)
        frame_superior.pack(fill='x', pady=5)

        # Búsqueda de cliente
        ttk.Label(frame_superior, text="Cliente:").grid(row=0, column=0, padx=5, sticky='w')
        self.cliente_var = tk.StringVar()
        self.combo_cliente = ttk.Combobox(frame_superior, textvariable=self.cliente_var, width=30)
        self.combo_cliente.grid(row=0, column=1, padx=5)
        self.combo_cliente['values'] = [f"{c.id} - {c.nombre}" for c in self.clientes]
        self.combo_cliente.bind('<KeyRelease>', self.filtrar_clientes)

        # Fecha
        ttk.Label(frame_superior, text="Fecha:").grid(row=0, column=2, padx=5, sticky='w')
        self.fecha_entry = DateEntry(frame_superior, date_pattern='dd/mm/yyyy', width=12)
        self.fecha_entry.grid(row=0, column=3, padx=5)

        # Forma de pago
        ttk.Label(frame_superior, text="Forma pago:").grid(row=1, column=0, padx=5, sticky='w')
        self.pago_var = tk.StringVar(value="Contado")
        ttk.Combobox(frame_superior, values=["Contado", "Crédito"], textvariable=self.pago_var, width=8).grid(row=1, column=1, padx=5, sticky='w')

        # Medio de pago
        ttk.Label(frame_superior, text="Medio pago:").grid(row=1, column=2, padx=5, sticky='w')
        self.medio_var = ttk.Combobox(frame_superior, values=["Efectivo", "Cheque", "Transferencia"], width=12)
        self.medio_var.set("Efectivo")
        self.medio_var.grid(row=1, column=3, padx=5, sticky='w')


        # Sección productos
        frame_productos = ttk.LabelFrame(main_frame, text="Agregar Productos")
        frame_productos.pack(fill='x', pady=5)

        # Búsqueda de productos
        ttk.Label(frame_productos, text="Buscar producto:").grid(row=0, column=0, padx=5, sticky='w')
        self.buscar_var = tk.StringVar()
        self.combo_producto = ttk.Combobox(frame_productos, textvariable=self.buscar_var, width=25)
        self.combo_producto.grid(row=0, column=1, padx=5)
        self.combo_producto['values'] = [p.descripcion for p in self.productos]
        self.combo_producto.bind('<KeyRelease>', self.filtrar_productos)


        ttk.Label(frame_productos, text="Cantidad:").grid(row=0, column=2, padx=5, sticky='w')
        self.cantidad_var = tk.StringVar()
        self.entry_cantidad = ttk.Entry(frame_productos, textvariable=self.cantidad_var, width=5)
        self.entry_cantidad.grid(row=0, column=3, padx=5, sticky='w')

        # Descripción general de la factura
        ttk.Label(frame_superior, text="Descripción:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.descripcion_var = tk.StringVar()
        ttk.Entry(frame_superior, textvariable=self.descripcion_var, width=50).grid(row=2, column=1, columnspan=3, padx=5, pady=5, sticky='w')


        ttk.Button(frame_productos, text="Agregar", command=self.agregar_producto).grid(row=0, column=6, padx=5)

        # Tabla de productos
        self.tree = ttk.Treeview(main_frame, columns=("desc", "pc", "pv", "iva", "cant", "sub"), show="headings")
        columnas = [
            ("desc", "Descripción", 200),
            ("pc", "P. Compra", 80),
            ("pv", "P. Venta", 80),
            ("iva", "IVA", 60),
            ("cant", "Cantidad", 60),
            ("sub", "Subtotal", 80)
        ]
        for col, text, width in columnas:
            self.tree.heading(col, text=text)
            self.tree.column(col, width=width, anchor='center')
        self.tree.pack(fill='both', expand=True, pady=5)

        # Sección inferios - Controles y totales
        frame_inferior = ttk.Frame(main_frame)
        frame_inferior.pack(fill='x', pady=5)

        ttk.Button(frame_inferior, text="Eliminar Selección", command=self.eliminar_producto).grid(row=0, column=0, padx=5)

        # Totales
        self.total_exento = tk.StringVar(value="0")
        self.total_iva5 = tk.StringVar(value="0")
        self.total_iva10 = tk.StringVar(value="0")
        self.total_general = tk.StringVar(value="0")

        ttk.Label(frame_inferior, text="Exento:").grid(row=0, column=1, padx=10)
        ttk.Label(frame_inferior, textvariable=self.total_exento).grid(row=0, column=2)
        ttk.Label(frame_inferior, text="IVA 5%:").grid(row=0, column=3, padx=10)
        ttk.Label(frame_inferior, textvariable=self.total_iva5).grid(row=0, column=4)
        ttk.Label(frame_inferior, text="IVA 10%:").grid(row=0, column=5, padx=10)
        ttk.Label(frame_inferior, textvariable=self.total_iva10).grid(row=0, column=6)
        ttk.Label(frame_inferior, text="Total General:").grid(row=0, column=7, padx=10)
        ttk.Label(frame_inferior, textvariable=self.total_general).grid(row=0, column=8)

        ttk.Button(frame_inferior, text="Guardar Factura", command=self.guardar_factura).grid(row=0, column=9, padx=10)

    def filtrar_clientes(self, event=None):
        busqueda = self.cliente_var.get().lower()
        filtrados = [c for c in self.clientes if busqueda in f"{c.id} - {c.nombre}".lower()]
        self.combo_cliente['values'] = [f"{c.id} - {c.nombre}" for c in filtrados]
        self.combo_cliente.event_generate('<Down>')  # Mostrar dropdown si hay coincidencias

    def filtrar_productos(self, event=None):
        busqueda = self.buscar_var.get().lower()
        filtrados = [p.descripcion for p in self.productos if busqueda in p.descripcion.lower()]
        if filtrados:
            self.combo_producto['values'] = filtrados
            self.combo_producto.event_generate('<Down>')  # Muestra el dropdown al escribir


    def validar_cantidad(self):
        try:
            return int(self.cantidad_var.get()) > 0
        except:
            return False

    def agregar_producto(self):
        if not self.validar_cantidad():
            messagebox.showerror("Error", "Cantidad inválida")
            return

        # Buscar el producto por descripción en la lista completa
        producto = next((p for p in self.productos if p.descripcion == self.combo_producto.get()), None)

        if not producto:
            messagebox.showerror("Error", "Producto no encontrado")
            return

        cantidad = int(self.cantidad_var.get())
        if producto.stock < cantidad:
            messagebox.showerror("Error", "Stock insuficiente")
            return

        # Calcular subtotal y agregar a tabla
        subtotal = producto.precio_venta * cantidad
        self.tree.insert('', 'end', values=(
            producto.descripcion,
            f"{producto.precio_compra:.0f}",
            f"{producto.precio_venta:.0f}",
            f"{producto.iva.value}%" if producto.iva != IVATipo.EXENTO else "Exento",
            cantidad,
            f"{subtotal:.0f}"
        ))

        # Guardar producto y cantidad en lista para cálculos
        self.factura_productos.append((producto, cantidad))

        self.actualizar_totales()

        # Limpiar campos
        self.buscar_var.set("")
        self.cantidad_var.set("")


    def eliminar_producto(self):
        seleccionados = self.tree.selection()
        if seleccionados:
            for item in seleccionados:
                index = self.tree.index(item)
                self.tree.delete(item)
                if 0 <= index < len(self.factura_productos):
                    del self.factura_productos[index]
            self.actualizar_totales()


    def actualizar_totales(self):
        exento = iva5 = iva10 = total = 0
        
        for prod, cant in self.factura_productos:
            subtotal = prod.precio_venta * cant
            if prod.iva == IVATipo.EXENTO:
                exento += subtotal
            elif prod.iva == IVATipo.IVA5:
                iva5 += subtotal * 0.05
            elif prod.iva == IVATipo.IVA10:
                iva10 += subtotal * 0.10
            total += subtotal

        total_general = total + iva5 + iva10
        
        self.total_exento.set(f"{exento:.0f}")
        self.total_iva5.set(f"{iva5:.0f}")
        self.total_iva10.set(f"{iva10:.0f}")
        self.total_general.set(f"{total_general:.0f}")

    # Método privado para generar factura en TXT
    def _generar_factura_txt(self, factura, detalles, cliente, ruta='factura.txt'):
        try:
            with open(ruta, 'w', encoding='utf-8') as f:
                f.write("======== FACTURA ELECTRÓNICA ========\n")
                f.write(f"Fecha: {factura.fecha.strftime('%d/%m/%Y')}\n")
                f.write(f"Cliente: {cliente.nombre} | RUC: {cliente.ruc} | Tel: {cliente.telefono}\n")
                f.write(f"Forma de Pago: {factura.forma_pago} | Medio: {factura.medio_pago}\n")
                f.write(f"Descripción: {factura.descripcion}\n")
                f.write("\n------ Detalles de Productos ------\n")

                total_general = 0

                for detalle in detalles:
                    producto = detalle.producto
                    cantidad = detalle.cantidad
                    precio_unit = producto.precio_venta
                    subtotal = cantidad * precio_unit
                    total_general += subtotal

                    f.write(f"{producto.descripcion} | Cantidad: {cantidad} | Precio Unit.: {precio_unit:.2f} | Subtotal: {subtotal:.2f}\n")

                f.write("\n====================================\n")
                f.write(f"TOTAL A PAGAR: {total_general:.2f} Gs\n")
                f.write("====================================\n")

            print("Factura generada exitosamente en", ruta)

        except Exception as e:
            print("Error al generar la factura:", e)


    def guardar_factura(self):
        if not self.validar_factura():
            return

        try:
            cliente_id = int(self.cliente_var.get().split(' - ')[0])
            fecha = self.fecha_entry.get_date()
        except Exception as e:
            messagebox.showerror("Error", f"Datos inválidos: {str(e)}")
            return

        # Crear factura
        factura = Factura(
            cliente_id=cliente_id,
            fecha=fecha,
            forma_pago=self.pago_var.get(),
            medio_pago=self.medio_var.get(),
            descripcion = self.descripcion_var.get()  
        )
        
        session.add(factura)
        session.commit()

        # Agregar detalles
        for prod, cant in self.factura_productos:
            detalle = DetalleFactura(
                factura_id=factura.id,
                producto_id=prod.id,
                cantidad=cant
            )
            session.add(detalle)
            # Actualizar stock
            prod.stock -= cant
        
        session.commit()

        # Recargar factura con detalles y cliente
        factura_db = session.query(Factura).filter(Factura.id == factura.id).one()

        # Generar archivo TXT con la factura
        ruta_txt = f'factura_{factura.id}.txt'
        self._generar_factura_txt(factura_db, factura_db.detalles, factura_db.cliente, ruta=ruta_txt)
        
        messagebox.showinfo("Éxito", f"Factura #{factura.id} guardada")
        self.root.destroy()

    def validar_factura(self):
        if not self.cliente_var.get():
            messagebox.showerror("Error", "Seleccione un cliente")
            return False
        if not self.factura_productos:
            messagebox.showerror("Error", "Agregue al menos un producto")
            return False
        return True

if __name__ == "__main__":
    root = tk.Tk()
    FacturaApp(root)
    root.mainloop()