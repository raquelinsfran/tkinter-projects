import tkinter as tk
from tkinter import messagebox, ttk

class Movimientos:
    def __init__(self, root):
        # Constructor principal de la clase.
        self.root = root
        self.root.title("Movimientos")
        self.root.geometry("800x500")
        self.root.resizable(False, False)

        # Estilos para la tabla
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", 
                        background="#f0f0f0",
                        foreground="black",
                        rowheight=25,
                        fieldbackground="#f0f0f0")
        style.map("Treeview", background=[("selected", "#347083")])

        # Variables de estado
        self.total_ingreso = 0
        self.total_egreso = 0
        self.cantidad_ingresos = 0
        self.cantidad_egresos = 0
        self.bloqueado = tk.StringVar(value="No") # Controla el estado de bloqueo

        self.build_interface() # Construye la interfaz gráfica

    def build_interface(self):
        # Construcción de la interfaz gráfica
        # --- FRAME SUPERIOR: Entrada y botones principales---
        top_frame = tk.Frame(self.root, padx=10, pady=10)
        top_frame.pack(fill="x")

        tk.Label(top_frame, text="Ingrese el Monto:").grid(row=0, column=0, sticky="w")
        self.monto_entry = tk.Entry(top_frame, width=15)
        self.monto_entry.grid(row=0, column=1, padx=5)

        tk.Button(top_frame, text="Ingreso", width=10, command=self.registrar_ingreso).grid(row=0, column=2, padx=5)
        tk.Button(top_frame, text="Egreso", width=10, command=self.registrar_egreso).grid(row=0, column=3, padx=5)
        tk.Button(top_frame, text="Reiniciar", width=10, command=self.reiniciar).grid(row=0, column=4, padx=5)

        # --- FRAME IZQUIERDO: Informacion resumen---
        info_frame = tk.LabelFrame(self.root, text="Resumen", padx=10, pady=10)
        info_frame.place(x=10, y=60, width=370, height=240)

        self.lbl_total_ingreso = tk.Label(info_frame, text="Total ingreso: 0")
        self.lbl_total_ingreso.grid(row=0, column=0, sticky="w")

        self.lbl_cantidad_ingreso = tk.Label(info_frame, text="Cantidad de ingresos: 0")
        self.lbl_cantidad_ingreso.grid(row=1, column=0, sticky="w")

        self.lbl_total_egreso = tk.Label(info_frame, text="Total egreso: 0")
        self.lbl_total_egreso.grid(row=2, column=0, sticky="w")

        self.lbl_cantidad_egreso = tk.Label(info_frame, text="Cantidad de egresos: 0")
        self.lbl_cantidad_egreso.grid(row=3, column=0, sticky="w")

        self.lbl_balance = tk.Label(info_frame, text="Balance: 0")
        self.lbl_balance.grid(row=4, column=0, sticky="w")

        self.lbl_estado = tk.Label(info_frame, text="Estado: Neutro", font=("Arial", 12, "bold"), fg="black", width=30, anchor="w", bg="#e0e0e0")
        self.lbl_estado.grid(row=5, column=0, sticky="w")

        # --- FRAME DERECHO: Opciones de control (bloqueo) ---
        bloqueado_frame = tk.LabelFrame(self.root, text="Opciones", padx=10, pady=10)
        bloqueado_frame.place(x=400, y=60, width=380, height=100)

        tk.Label(bloqueado_frame, text="¿Bloqueado?").grid(row=0, column=0, sticky="w")
        tk.Radiobutton(bloqueado_frame, text="Sí", variable=self.bloqueado, value="Sí").grid(row=0, column=1)
        tk.Radiobutton(bloqueado_frame, text="No", variable=self.bloqueado, value="No").grid(row=0, column=2)

        # --- FRAME DE TABLA: movimientos realizados ---
        tabla_frame = tk.LabelFrame(self.root, text="Tabla de Movimientos", padx=10, pady=10)
        tabla_frame.place(x=10, y=310, width=770, height=180)

        columnas = ("tipo", "monto", "balance")
        self.tabla = ttk.Treeview(tabla_frame, columns=columnas, show="headings")
        self.tabla.heading("tipo", text="Tipo")
        self.tabla.heading("monto", text="Monto")
        self.tabla.heading("balance", text="Balance actual")

        self.tabla.column("tipo", width=150, anchor="center")
        self.tabla.column("monto", width=150, anchor="center")
        self.tabla.column("balance", width=150, anchor="center")
        self.tabla.pack(fill="both", expand=True)

    def registrar_ingreso(self):
        # Método para registrar un ingreso.
        monto = self.obtener_monto()
        if monto is None: return

        self.total_ingreso += monto
        self.cantidad_ingresos += 1
        self.actualizar_balance()
        self.insertar_movimiento("Ingreso", monto)

    def registrar_egreso(self):
        # Método para registrar un egreso.
        monto = self.obtener_monto()
        if monto is None: return

        self.total_egreso += monto
        self.cantidad_egresos += 1
        self.actualizar_balance()
        self.insertar_movimiento("Egreso", monto)

    def obtener_monto(self):
        # Método para obtener el monto ingresado en la entrada y validarlo.
        try:
            monto = float(self.monto_entry.get())
            if monto <= 0:
                messagebox.showwarning("Valor inválido", "El monto debe ser mayor a cero.")
                return None
            return monto
        except ValueError:
            messagebox.showerror("Entrada inválida", "Ingrese un monto válido.")
            return None

    def actualizar_balance(self):
        # Método para actualizar el balance y los labels de resumen.
        balance = self.total_ingreso - self.total_egreso

        # Actualizar los labels de resumen
        self.lbl_total_ingreso.config(text=f"Total ingreso: {self.total_ingreso}")
        self.lbl_cantidad_ingreso.config(text=f"Cantidad de ingresos: {self.cantidad_ingresos}")
        self.lbl_total_egreso.config(text=f"Total egreso: {self.total_egreso}")
        self.lbl_cantidad_egreso.config(text=f"Cantidad de egresos: {self.cantidad_egresos}")
        self.lbl_balance.config(text=f"Balance: {balance}")

        # Actualizar el estado según el balance
        if balance <= -10000000:
            self.actualizar_estado("Quiebra", "red")
        elif -9999999 <= balance <= -1:
            self.actualizar_estado("Balance negativo", "orange")
        elif balance == 0:
            self.actualizar_estado("Neutro", "black")
        elif 1 <= balance <= 9999999:
            self.actualizar_estado("Balance positivo", "green")
        else:
            self.actualizar_estado("Superávit", "blue")


    def insertar_movimiento(self, tipo, monto):
        # Método para insertar un movimiento en la tabla.
        balance = self.total_ingreso - self.total_egreso
        self.tabla.insert("", "end", values=(tipo, monto, balance))
        self.monto_entry.delete(0, tk.END)

    def reiniciar(self):
        # Método para reiniciar todos los valores y la tabla.
        if self.bloqueado.get() == "Sí":
            self.actualizar_estado("Reinicio bloqueado", "red")
            messagebox.showwarning("Bloqueado", "La función está bloqueada.")
            return

        if (self.total_ingreso == 0 and self.total_egreso == 0 and
            self.cantidad_ingresos == 0 and self.cantidad_egresos == 0):
            self.actualizar_estado("Reinicio innecesario", "orange")
            messagebox.showinfo("Sin cambios", "Todos los valores ya están en cero.")
            return

        # Reiniciar todos los valores
        self.total_ingreso = 0
        self.total_egreso = 0
        self.cantidad_ingresos = 0
        self.cantidad_egresos = 0
        self.actualizar_balance()

        # Limpiar la tabla de movimientos
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        messagebox.showinfo("Reiniciado", "Todos los valores han sido reiniciados.")


    def actualizar_estado(self, estado, color):
        # Método para actualizar el estado en la etiqueta correspondiente.
        bg_color = {
            "red": "#ffcccc",
            "orange": "#ffe5b4",
            "black": "#e0e0e0",
            "green": "#ccffcc",
            "blue": "#cce5ff"
        }.get(color, "#f0f0f0")  # color de fondo por defecto

        self.lbl_estado.config(text=f"Estado: {estado}", fg=color, bg=bg_color)


# Ejecutar app
root = tk.Tk()
app = Movimientos(root)
root.mainloop()
