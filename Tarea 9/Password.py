import tkinter as tk
from tkinter import messagebox
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base
import bcrypt
import os

print("Valor de SALT desde entorno:", os.environ.get("SALT"))

# Conexión a la base de datos
engine = create_engine('mysql+pymysql://root@localhost/ejemplo')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# Modelo de Usuario
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(128), nullable=False)
    salt = Column(String(64), nullable=False)

# Crear las tablas si no existen
Base.metadata.create_all(engine)

# Crear nuevo usuario
def create_user(username, password):
    salt = bcrypt.gensalt()
    pepper = os.environ.get("SALT", "default_salt")  # Usamos tu variable de entorno SALT como pepper
    hashed_password = bcrypt.hashpw(password.encode() + pepper.encode(), salt)
    new_user = User(username=username, password=hashed_password.decode(), salt=salt.decode())
    session.add(new_user)
    session.commit()

# Verificar login
def verify_login(username, password):
    user = session.query(User).filter_by(username=username).first()
    if user:
        pepper = os.environ.get("SALT", "default_salt")
        if bcrypt.checkpw(password.encode() + pepper.encode(), user.password.encode()):
            return True
    return False

# Función de login en la interfaz
def login():
    username = username_entry.get()
    password = password_entry.get()

    if verify_login(username, password):
        messagebox.showinfo("Login", "¡Login exitoso!")
    else:
        messagebox.showerror("Error", "Nombre de usuario o contraseña incorrectos")

# Función de registro en la interfaz
def register():
    username = username_entry.get()
    password = password_entry.get()

    if username and password:
        create_user(username, password)
        messagebox.showinfo("Registro", "Usuario creado exitosamente")
    else:
        messagebox.showerror("Error", "Por favor, complete ambos campos")

# Interfaz con Tkinter
app = tk.Tk()
app.title("Login")
app.geometry("300x200")

tk.Label(app, text="Username").grid(row=0, column=0, padx=10, pady=10)
tk.Label(app, text="Password").grid(row=1, column=0, padx=10, pady=10)

username_entry = tk.Entry(app)
password_entry = tk.Entry(app, show="*")

username_entry.grid(row=0, column=1, padx=10, pady=10)
password_entry.grid(row=1, column=1, padx=10, pady=10)

login_button = tk.Button(app, text="Login", command=login)
login_button.grid(row=2, column=0, columnspan=2, pady=10)

register_button = tk.Button(app, text="Registrar", command=register)
register_button.grid(row=3, column=0, columnspan=2, pady=10)

app.mainloop()
