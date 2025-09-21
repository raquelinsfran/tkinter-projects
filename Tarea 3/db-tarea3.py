import mysql.connector

# Función para conectar con la base de datos
def conectar_bd():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="pais"
    )

# Función para agregar un país a la tabla
def cargar_pais():
    db = conectar_bd()
    cursor = db.cursor()

    nombre = input("Ingrese el nombre del país: ")
    poblacion = int(input("Ingrese su población : "))
    superficie = float(input("Ingrese la superficie en km²: "))
    lengua = input("Ingrese la lengua principal: ")

    sql = "INSERT INTO paises (NombrePais, PoblacionPais, SuperficiePais, LenguaPais) VALUES (%s, %s, %s, %s)"
    valores = (nombre, poblacion, superficie, lengua)

    cursor.execute(sql, valores)
    db.commit()

    print("\n✅ País agregado correctamente.")
    cursor.close()
    db.close()

# Función para listar los países de la tabla
def listar_paises():
    db = conectar_bd()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM paises")
    resultados = cursor.fetchall()

    print("\n📋 Lista de países:\n")
    print("ID | Nombre | Población | Superficie | Lengua ")
    print("-" * 60)

    for pais in resultados:
        print(f"{pais[0]} | {pais[1]} | {pais[2]} | {pais[3]} km² | {pais[4]} ")
        print("-" * 60)
    cursor.close()
    db.close()

# Función para mostrar el menú
def mostrar_menu():
    while True:
        print("\n🌎 PAISES DEL MUNDO")
        print("1 - Cargar país")
        print("2 - Listar países")
        print("3 - Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cargar_pais()
        elif opcion == "2":
            listar_paises()
        elif opcion == "3":
            print("👋 Gracias por usar el programa...")
            break
        else:
            print("⚠️ Opción no válida, intente nuevamente.")

# Ejecutar el programa
if __name__ == "__main__":
    mostrar_menu()
