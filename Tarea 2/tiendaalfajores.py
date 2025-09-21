import datetime

# Variables iniciales
cantidad_alfajores = 0
precio_alfajor = 0

def mostrar_menu():
    print("\n¡Buen día Mónica! ¿Qué necesitas hacer hoy?")
    print("1- Saber cuántos alfajores tengo en el depósito")
    print("2- Ingresar alfajores al depósito")
    print("3- Cambiar precio de venta")
    print("4- Vender alfajores")
    print("5- Salir")
    print("-" * 20)

def ver_cantidad_alfajores():
    fecha = datetime.datetime.now().strftime("%d/%m/%Y")
    print(f"\n{fecha}")
    print(f"Actualmente hay {cantidad_alfajores} alfajores en el depósito.")

def ingresar_alfajores():
    global cantidad_alfajores
    try:
        cantidad = int(input("\nIngrese la cantidad de alfajores a ingresar: "))
        if cantidad < 1:
            print("⚠️ La cantidad mínima a ingresar es de uno.")
        elif cantidad > 1000:
            print("⚠️ No tenemos espacio para tantos alfajores.")
        else:
            cantidad_alfajores += cantidad
            print(f"✅ Se han agregado {cantidad} alfajores. Total en depósito: {cantidad_alfajores}.")
    except ValueError:
        print("⚠️ Solo se pueden ingresar números enteros.")

def cambiar_precio():
    global precio_alfajor
    try:
        precio = float(input("\nIngrese el nuevo precio de los alfajores: "))
        if precio <= 0:
            print("⚠️ El precio debe ser mayor a 0.")
        elif precio <= 1000:
            print("⚠️ ¡Eso es muy barato! No podemos vender tan barato.")
        elif precio == precio_alfajor:
            print("⚠️ Oops! Este ya es nuestro precio actual.")
        else:
            precio_alfajor = precio
            print(f"✅ Nuevo precio establecido: ${precio_alfajor:.2f} por alfajor.")
    except ValueError:
        print("⚠️ Solo se pueden ingresar valores numéricos.")

def vender_alfajores():
    global cantidad_alfajores
    if precio_alfajor == 0:
        print("⚠️ No puedes vender alfajores sin antes tener un precio.")
        return

    if cantidad_alfajores == 0:
        print("\n⚠️ No hay alfajores en el depósito para vender.")
        return
    try:
        cantidad = int(input("\nIngrese la cantidad de alfajores a vender: "))
        if cantidad < 1:
            print("⚠️ Debe vender al menos un alfajor.")
        elif cantidad > cantidad_alfajores:
            print("⚠️ No hay suficientes alfajores para vender.")
        else:
            cantidad_alfajores -= cantidad
            total_venta = cantidad * precio_alfajor
            print(f"✅ Se han vendido {cantidad} alfajores por un total de ${total_venta:.2f}.")
            print(f"Quedan {cantidad_alfajores} alfajores en el depósito.")
    except ValueError:
        print("⚠️ Solo se pueden ingresar números enteros.")


while True:
    mostrar_menu()
    opcion = input("Ingrese una opción: \n").strip()

    if opcion == "1":
        ver_cantidad_alfajores()
    elif opcion == "2":
        ingresar_alfajores()
    elif opcion == "3":
        cambiar_precio()
    elif opcion == "4":
        vender_alfajores()
    elif opcion == "5":
        print("\n👋 ¡Hasta luego, Mónica! Que tengas un gran día.")
        break
    else:
        print("\n⚠️ Opción no válida, intenta nuevamente.")
