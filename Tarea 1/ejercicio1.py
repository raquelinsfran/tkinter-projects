import random

while True:
    try:
        total_compra = float(input("Ingrese el total de la compra en $: \n"))
    except ValueError:
        print("El valor ingresado no es válido")
        continue

    if total_compra < 100:
        print("\nSu gasto es menor a $100.000. No aplica a la promoción :(")
    else:
        print("\nSu gasto es mayor a $100.000 :D! Aplica a una promocion de descuento aleatoria segun la siguiente tabla.")
        # TABLA DE DESCUENTOS
        print("\n\nTABLA DE DESCUENTOS")
        print("COLOR \t\tDESCUENTO")
        print("BOLA BLANCA \t\tSIN DESCUENTO")
        print("BOLA ROJA \t\t18%")
        print("BOLA VERDE \t\t28%")
        print("BOLA AMARILLA \t\t25%")
        print("BOLA AZUL \t\t58%")

        numero = random.randint(0, 4)

        bolas = {
            0: ("BOLA BLANCA", 0),
            1: ("BOLA ROJA", 18),
            2: ("BOLA VERDE", 28),
            3: ("BOLA AMARILLA", 25),
            4: ("BOLA AZUL", 58)
        }

        color, descuento = bolas[numero]
        print(f"\nSu bola es {color} así que obtiene un descuento!!!")

        if descuento == 0:
            print("Lo sentimos, esta vez no obtiene descuento :(")
        else:
            print(f"Felicidades, ha ganado un descuento del {descuento}%")
            descuento_total = total_compra * (descuento / 100)
            total_pagar = total_compra - descuento_total
            print(f"Su nuevo precio a pagar es de ${total_pagar:.2f}")

    opcion = input("\nSi desea salir, presione 1, de lo contrario presione otro número: ")
    if opcion == "1":
        break

print("\n\nGracias por usar nuestro programa! :)")
