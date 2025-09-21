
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

#Funcion para borrar un pais
def borrar_pais():
    db = conectar_bd()
    cursor = db.cursor()

    try:
        id_pais = int(input("Ingrese el ID del país a borrar: "))

        cursor.execute("SELECT COUNT(*) FROM paises WHERE idPais = %s", (id_pais,))
        existe = cursor.fetchone()[0]

        if existe == 0:
            print("\n❌ Error: El país con ese ID no existe.")
        else:
            cursor.execute("DELETE FROM paises WHERE idPais = %s", (id_pais,))
            db.commit()
            print("\n✅ País borrado correctamente.")

    except ValueError:
        print("\n❌ Error: Ingrese un ID válido (número entero).")
    
    finally:
        cursor.close()
        db.close()


#Funcion para actualizar un pais
def actualizar_pais():
    db = conectar_bd()
    cursor = db.cursor()  

    id_pais = int(input("Ingrese el ID del país a actualizar: "))
    nombre = input("Ingrese el nombre del país: ")
    poblacion = int(input("Ingrese su población : "))
    superficie = float(input("Ingrese la superficie en km²: "))
    lengua = input("Ingrese la lengua principal: ")

    sql = "UPDATE paises SET NombrePais = %s, PoblacionPais = %s, SuperficiePais = %s, LenguaPais = %s WHERE idPais = %s"
    valores = (nombre, poblacion, superficie, lengua, id_pais)

    cursor.execute(sql, valores)
    db.commit()

    print("\n✅ País actualizado correctamente.")
    cursor.close()
    db.close()  

#Listar paises con poblacion superior a un parametro ingresado por el usuario
def listar_paises_poblacion():
    db = conectar_bd()
    cursor = db.cursor()

    poblacion = int(input("Ingrese la población mínima: "))

    sql = "SELECT * FROM paises WHERE PoblacionPais > %s"
    valores = (poblacion,)

    cursor.execute(sql, valores)
    resultados = cursor.fetchall()

    print("\n📋 Lista de países con población mayor a", poblacion, ":\n")
    print("ID | Nombre | Población | Superficie | Lengua ")
    print("-" * 60)

    for pais in resultados:
        print(f"{pais[0]} | {pais[1]} | {pais[2]} | {pais[3]} km² | {pais[4]} ")
        print("-" * 60)
    cursor.close()
    db.close()

#Listar paises por poblacion en orden ascendente
def listar_paises_poblacion_asc():
    db = conectar_bd()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM paises ORDER BY PoblacionPais ASC")
    resultados = cursor.fetchall()

    print("\n📋 Lista de países ordenados por población de menor a mayor:\n")
    print("ID | Nombre | Población | Superficie | Lengua ")
    print("-" * 60)

    for pais in resultados:
        print(f"{pais[0]} | {pais[1]} | {pais[2]} | {pais[3]} km² | {pais[4]} ")
        print("-" * 60)
    cursor.close()
    db.close()

# Función para listar países con coincidencias aproximadas en el nombre
def listar_paises_coincidencia():
    db = conectar_bd()
    cursor = db.cursor()

    while True:
        nombre = input("Ingrese el nombre del país o parte de él: ").strip()
        if nombre:
            break
        print("⚠️ Debe ingresar al menos una letra para buscar.")

    try:
        sql = "SELECT * FROM paises WHERE NombrePais LIKE %s"
        valores = (f"%{nombre}%",)

        cursor.execute(sql, valores)
        resultados = cursor.fetchall()

        if not resultados:
            print(f"\n🔍 No se encontraron países que coincidan con '{nombre}'.")
        else:
            print(f"\n📋 Lista de países con nombres similares a '{nombre}':\n")
            print("ID | Nombre | Población | Superficie | Lengua ")
            print("-" * 60)
            for pais in resultados:
                print(f"{pais[0]} | {pais[1]} | {pais[2]} | {pais[3]} km² | {pais[4]}")
                print("-" * 60)
    
    except mysql.connector.Error as err:
        print(f"❌ Error al buscar países: {err}")

    cursor.close()
    db.close()


#Función para eliminar países con población y superficie menores a valores ingresados por el usuario
def eliminar_paises():
    db = conectar_bd()
    cursor = db.cursor()

    try:
        poblacion_min = int(input("Ingrese el valor de población mínima: "))
        superficie_min = float(input("Ingrese el valor de superficie mínima en km²: "))

        sql = "DELETE FROM paises WHERE PoblacionPais < %s AND SuperficiePais < %s"
        valores = (poblacion_min, superficie_min)

        cursor.execute(sql, valores)
        db.commit()

        if cursor.rowcount > 0:
            print(f"\n✅ Se eliminaron {cursor.rowcount} países con población menor a {poblacion_min} y superficie menor a {superficie_min} km².")
        else:
            print("\n🔍 No se encontraron países que cumplan con los criterios para eliminar.")

    except ValueError:
        print("⚠️ Entrada inválida. Asegúrese de ingresar valores numéricos correctos.")
    except mysql.connector.Error as err:
        print(f"❌ Error al eliminar países: {err}")
    finally:
        cursor.close()
        db.close()

#Actualizar la población de todos los países para un incremento de x por ciento
def actualizar_poblacion():
    db = conectar_bd()
    cursor = db.cursor()

    try:
        incremento = float(input("Ingrese el incremento porcentual de la población: "))

        sql = "UPDATE paises SET PoblacionPais = PoblacionPais + (PoblacionPais * %s / 100)"
        valores = (incremento,)

        cursor.execute(sql, valores)
        db.commit()

        print(f"\n✅ Se actualizó la población de todos los países en un {incremento}%.")

    except ValueError:
        print("⚠️ Entrada inválida. Asegúrese de ingresar un valor numérico correcto.")
    except mysql.connector.Error as err:
        print(f"❌ Error al actualizar la población: {err}")
    finally:
        cursor.close()
        db.close()

# Función para mostrar el menú
def mostrar_menu():
    while True:
        print("\n🌎 PAISES DEL MUNDO")
        print("1 - Cargar país")
        print("2 - Listar países")
        print("3 - Borrar país")
        print("4 - Actualizar país")
        print("5 - Listar países con población mayor a un valor ingresado")
        print("6 - Listar países por población de menor a mayor")
        print("7 - Listar países con nombres similares")
        print("8 - Eliminar países por población y superficie")
        print("9 - Actualizar población de países")
        print("10 - Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cargar_pais()
        elif opcion == "2":
            listar_paises()
        elif opcion == "3":
            borrar_pais()
        elif opcion == "4":
            actualizar_pais()   
        elif opcion == "5":
            listar_paises_poblacion()
        elif opcion == "6":
            listar_paises_poblacion_asc()
        elif opcion == "7":
            listar_paises_coincidencia()
        elif opcion == "8":
            eliminar_paises()
        elif opcion == "9":
            actualizar_poblacion()
        elif opcion == "10":
            print("👋 Gracias por usar el programa...")
            break
        else:
            print("⚠️ Opción no válida, intente de nuevo.")

# Ejecutar el programa
if __name__ == "__main__":
    mostrar_menu()



