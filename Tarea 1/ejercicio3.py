categorias = {
    1: ("FAVORITOS", 2.50, 0.50),
    2: ("NUEVOS", 3.00, 0.75),
    3: ("ESTRENOS", 3.50, 1.00),
    4: ("SUPER ESTRENOS", 4.00, 1.50)
}

while True:
    
    print("\nTABLA DE CATEGORÍAS DE PELÍCULAS")
    print("{:<15} {:<10} {:<10} {:<20}".format("CATEGORÍA", "PRECIO", "CÓDIGO", "RECARGO/DÍA"))
    print("-" * 60)
    for codigo, (categoria, precio, recargo) in categorias.items():
        print("{:<15} ${:<9.2f} {:<10} ${:<.2f}".format(categoria, precio, codigo, recargo))
    
    try:
        codigo_input = int(input("\nINTRODUZCA EL CÓDIGO DE LA CATEGORÍA DE LA PELÍCULA: "))
    except ValueError:
        print("El valor ingresado no es válido. Intente de nuevo.")
        continue

    if codigo_input not in categorias:
        print("El código ingresado no es válido. Intente de nuevo.")
        continue

    categoria, precio, recargo = categorias[codigo_input]

    try:
        dias = int(input("INTRODUZCA EL NÚMERO DE DÍAS DE ATRASO EN LA DEVOLUCIÓN: "))
        if dias < 0:
            print("El número de días no puede ser negativo.")
            continue
    except ValueError:
        print("El valor ingresado no es válido. Intente de nuevo.")
        continue

    total = precio + (dias * recargo)
    print(f"\nEL TOTAL A PAGAR ES: ${total:.2f} dólares")
    

    opcion = input("\nSI DESEA SALIR PRESIONE 1, O DE LO CONTRARIO PRESIONE OTRO NÚMERO: ")
    if opcion == "1":
        break

print("\n¡Gracias por usar el programa!")
