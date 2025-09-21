productos = {
    1: ("CINTURON", 15.00),
    2: ("CAMISA", 20.00),
    3: ("PANTALONES", 25.00),
    4: ("CORBATA", 10.00),
    5: ("ZAPATOS", 30.00),
    6: ("CHAQUETA", 50.00), 
    7: ("FALDAS", 5.00),
    8: ("GORRAS", 40.00),  
    9: ("SUETER", 60.00),
    10: ("CALCETINES", 6.00)
}

total_a_pagar = 0

while True: 
    print("\n\nElige un producto de la siguiente lista:")
    print("\nTABLA DE PRODUCTOS")
    print(f"{'PRODUCTO':.<25} CODIGO")
    for codigo, (producto, precio) in productos.items():
        # Se utiliza f"{producto:.<25}" para que el nombre se rellene con puntos hasta 25 caracteres
        print(f"{producto:.<25} {codigo}")
    
    try:
        codigo_producto = int(input("\nIngrese el código del producto: "))
        if codigo_producto not in productos:
            print("El código ingresado no es válido, intente de nuevo.")
            continue
        producto, precio = productos[codigo_producto]
        print(f"\nSelecciono {producto} con un precio individual de ${precio:.2f}")
        cantidad = int(input("\nIngrese la cantidad que desea comprar: ")) 
        
        if cantidad <= 0:
            print("La cantidad ingresada no es válida, intente de nuevo.")
            continue
        subtotal = precio * cantidad
        total_a_pagar += subtotal
        print(f"\nEl total a pagar por {cantidad} {producto} es de ${subtotal:.2f}")
    except ValueError:
        print("El valor ingresado no es válido")
        continue
    opcion = input("\nSi desea salir, presione 1, de lo contrario presione otro número: ")
    if opcion == "1":
        break

print(f"\n\nEl total a pagar por todos los productos es de ${total_a_pagar:.2f}")
print("\n\n¡Gracias por usar nuestro programa! :)")
