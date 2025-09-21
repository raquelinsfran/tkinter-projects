# Genera los primeros 1000 múltiplos de 5
for i in range(1, 1001):  
    numero = i * 5
    resto = numero % 3  
    
    if resto == 0:
        print(f"{numero}: La división es exacta")
    else:
        print(f"{numero}: Resto de la división entre 3 es {resto}")

