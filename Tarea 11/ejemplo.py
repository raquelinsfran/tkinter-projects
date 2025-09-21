#Escriba un programa que pida al usuario ingresar 5 números uno por uno. 
# El programa debe imprimir: ● “Par” si el número es par. ● “Impar” si el número es impar. 
# Al final, debe mostrar cuántos números pares se ingresaron.

print("Ingrese 5 números:")
numeros_pares = 0
for i in range(5):
    numero = int(input(f"Número {i + 1}: "))
    if numero % 2 == 0:
        print("Par")
        numeros_pares += 1
    else:
        print("Impar")
print(f"Se ingresaron {numeros_pares} números pares.")  