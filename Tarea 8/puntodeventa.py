import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.simpledialog as simpledialog
import mysql.connector

modo_actual = "Cajero"
codigo_supervisor = "super123"  # Código para supervisor

def conectar_bd():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="producto"
    )

productos_iniciales = [
    ("7791293042285", "Coca-Cola", 5000, 1),
    ("4002043956769", "Papitas", 3000, 2),
    ("4716182049987", "Chocolatina", 2500, 3),
    ("7899089481130", "Agua Mineral", 2000, 5)
]

def insertar_productos_iniciales():
    conn = conectar_bd()
    cursor = conn.cursor()

    # Verificar si ya hay productos
    cursor.execute("SELECT COUNT(*) FROM productos")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:
        for codigo, descripcion, precio, cantidad in productos_iniciales:
            cursor.execute(
                "INSERT INTO productos (codigo, descripcion, precio_unitario, cantidad) VALUES (%s, %s, %s, %s)",
                (codigo, descripcion, precio, cantidad)
            )
        print("[INFO] Productos iniciales insertados.")
    else:
        print("[INFO] La base de datos ya contiene productos. No se insertaron duplicados.")

    conn.commit()
    conn.close()

class PuntoVenta(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Supermercado X - Punto de Venta")
        self.geometry("900x650")
        self.conn = conectar_bd()
        self.crear_widgets()

    def crear_widgets(self):
        # Título y modo
        header_frame = tk.Frame(self)
        header_frame.pack(pady=5)

        self.titulo_label = tk.Label(header_frame, text="Supermercado X - Punto de Venta", font=("Arial", 20, "bold"))
        self.titulo_label.pack(side="left", padx=10)

        self.label_modo = tk.Label(header_frame, text=f"Modo actual: {modo_actual}", fg="blue", font=("Arial", 12))
        self.label_modo.pack(side="right", padx=10)

        # Ingreso de código
        self.codigo_entry = tk.Entry(self, font=("Arial", 16))
        self.codigo_entry.pack(pady=10)
        self.codigo_entry.focus()
        self.codigo_entry.bind("<Return>", self.buscar_producto)

        # Tabla de productos
        columnas = ("codigo", "descripcion", "precio", "cantidad", "subtotal")
        self.tree = ttk.Treeview(self, columns=columnas, show="headings")
        for col in columnas:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=150)
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)

        # Total
        self.total_label = tk.Label(self, text="Total: 0 Gs", font=("Arial", 18), fg="green")
        self.total_label.pack(pady=5)

        # Botones
        frame = tk.Frame(self)
        frame.pack(pady=10)

        # Botones de acción
        self.agregar_btn = tk.Button(frame, text="Agregar Producto (F1)", command=self.agregar_producto, width=20)
        self.agregar_btn.pack(side="left", padx=5)

        self.eliminar_btn = tk.Button(frame, text="Eliminar Producto (Ctrl+C)", command=self.eliminar_producto, width=20)
        self.eliminar_btn.pack(side="left", padx=5)

        self.nueva_venta_btn = tk.Button(frame, text="Nueva Venta (F2)", command=self.nueva_venta, width=20)
        self.nueva_venta_btn.pack(side="left", padx=5)

        # Accesos rápidos visibles
        accesos_frame = tk.Frame(self)
        accesos_frame.pack(pady=5)

        # Atajos de teclado
        self.bind("<F1>", lambda event: self.agregar_producto())
        self.bind("<Control-c>", lambda event: self.eliminar_producto())
        self.bind("<F2>", lambda event: self.nueva_venta())

    def agregar_producto(self):
        # Este método será el encargado de añadir un producto al listado de ventas
        codigo = self.codigo_entry.get().strip()
        if not codigo:
            messagebox.showwarning("Error", "Ingrese un código de producto.")
            return

        cursor = self.conn.cursor()
        cursor.execute("SELECT descripcion, precio_unitario FROM productos WHERE codigo = %s", (codigo,))
        resultado = cursor.fetchone()

        if resultado:
            descripcion, precio = resultado
            self.agregar_a_venta(codigo, descripcion, precio)
        else:
            if messagebox.askyesno("Producto no encontrado", "¿Desea agregar el producto manualmente?"):
                self.ventana_agregar_producto(codigo)

    def buscar_producto(self, event=None):
        codigo = self.codigo_entry.get().strip()
        print(f"[INFO] Código ingresado o escaneado: '{codigo}'")
        self.codigo_entry.delete(0, tk.END)

        if not codigo:
            messagebox.showwarning("Producto no encontrado", f"No se encontró el código: {codigo}")
            print(f"[ERROR] Código inválido o no registrado: {codigo}")
            return

        if not codigo.isdigit() or len(codigo) != 13:  # Verifica si el código es numérico o tenga la longitud correcta
            messagebox.showwarning("Código inválido", f"Código mal leído: '{codigo}'")
            print(f"[WARNING] Código sospechoso: '{codigo}'")
            return

        cursor = self.conn.cursor()
        cursor.execute("SELECT descripcion, precio_unitario FROM productos WHERE codigo = %s", (codigo,))
        resultado = cursor.fetchone()

        if resultado:
            descripcion, precio = resultado
            self.agregar_a_venta(codigo, descripcion, precio)
        else:
            # Producto no encontrado en la base de datos
            if messagebox.askyesno("No encontrado", "¿Desea agregar el producto manualmente?"):
                self.ventana_agregar_producto(codigo)
            else:
                messagebox.showinfo("Información", "Por favor, vuelva a intentar escanear el código o ingréselo manualmente.")
        
        # Regresar el foco al campo de entrada para facilitar el siguiente escaneo
        self.codigo_entry.focus()


    def agregar_a_venta(self, codigo, descripcion, precio):
        cantidad = 1
        # Crear ventana emergente
        top = tk.Toplevel(self)
        top.title("Ingresar Cantidad de la venta")
        top.geometry("250x100")

        tk.Label(top, text="Cantidad:").pack(pady=5)
        entry_cant = tk.Entry(top)
        entry_cant.pack()
        entry_cant.insert(0, cantidad)
        
        def confirmar_cantidad(event=None):
            try:
                cantidad = int(entry_cant.get()) if entry_cant.get() else 1
                if cantidad <= 0:
                    raise ValueError("Cantidad no válida")

                # Verificamos si el producto ya está en el treeview
                for child in self.tree.get_children():
                    datos = self.tree.item(child)["values"]
                    if datos[0] == codigo:
                        nueva_cant = datos[3] + cantidad
                        nuevo_sub = nueva_cant * float(precio)
                        self.tree.item(child, values=(codigo, descripcion, precio, nueva_cant, nuevo_sub))
                        self.calcular_total()
                        top.destroy()
                        return

                # Si no estaba en la lista
                self.tree.insert("", "end", values=(codigo, descripcion, precio, cantidad, float(precio) * cantidad))
                self.calcular_total()
                top.destroy()
            except ValueError:
                messagebox.showerror("Error", "Ingrese una cantidad válida")

        entry_cant.focus()
        tk.Button(top, text="Aceptar", command=confirmar_cantidad).pack(pady=5)
        # Hacer que Enter funcione también
        top.bind('<Return>', confirmar_cantidad)


    def calcular_total(self):
        total = 0
        for item in self.tree.get_children():
            total += float(self.tree.item(item)["values"][4])
        self.total_label.config(text=f"Total: {total:,.0f} Gs")

    def eliminar_producto(self):
        # Solicitar contraseña para eliminar producto
        password = simpledialog.askstring("Contraseña Supervisor", "Ingrese la contraseña de supervisor:", show="*")
        if password != codigo_supervisor:
            messagebox.showerror("Acceso Denegado", "Contraseña incorrecta.")
            return

        seleccionado = self.tree.selection()
        if not seleccionado:
            messagebox.showinfo("Aviso", "Seleccione un producto.")
            return

        self.tree.delete(seleccionado[0])
        self.calcular_total()

    def nueva_venta(self):
        self.tree.delete(*self.tree.get_children())
        self.total_label.config(text="Total: 0 Gs")

    def ventana_agregar_producto(self, codigo=""):
        # Agregar producto desde una nueva ventana
        password = simpledialog.askstring("Contraseña Supervisor", "Ingrese la contraseña de supervisor:", show="*")
        if password != codigo_supervisor:
            messagebox.showerror("Acceso Denegado", "Contraseña incorrecta.")
            return

        top = tk.Toplevel(self)
        top.title("Agregar Producto")
        top.geometry("300x250")

        tk.Label(top, text="Código de Barras:").pack()
        cod_entry = tk.Entry(top)
        cod_entry.pack()
        cod_entry.insert(0, codigo)

        tk.Label(top, text="Descripción:").pack()
        desc_entry = tk.Entry(top)
        desc_entry.pack()

        tk.Label(top, text="Precio:").pack()
        precio_entry = tk.Entry(top)
        precio_entry.pack()

        # La cantidad por defecto será 1
        cantidad = 1

        tk.Label(top, text="Cantidad:").pack()
        cant_entry = tk.Entry(top)
        cant_entry.pack()
        cant_entry.insert(0, cantidad)  # Inserta la cantidad por defecto

        def agregar_producto(event=None):  # Agregamos event para compatibilidad con el bind
            codigo = cod_entry.get()
            descripcion = desc_entry.get()
            precio = float(precio_entry.get())
            cantidad = int(cant_entry.get()) if cant_entry.get() else 1  # Si el campo está vacío, se asigna 1

            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO productos (codigo, descripcion, precio_unitario, cantidad) VALUES (%s, %s, %s, %s)",
                (codigo, descripcion, precio, cantidad)
            )
            self.conn.commit()
            top.destroy()
            self.agregar_a_venta(codigo, descripcion, precio)
    
        tk.Button(top, text="Agregar", command=agregar_producto).pack(pady=10)
        # Bind Enter para la ventana emergente
        top.bind('<Return>', agregar_producto)

if __name__ == "__main__":
    insertar_productos_iniciales()
    app = PuntoVenta()
    app.mainloop()