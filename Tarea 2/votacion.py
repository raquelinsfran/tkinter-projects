from collections import Counter

def obtener_colores_validos():
    colores_validos = input("Ingresa los colores válidos para la votacion (separados por comas): ").split(",")
    colores_validos = [color.strip() for color in colores_validos]
    return colores_validos

def votar(colores_validos):
    votos = []
    while True:
        print("\nSelecciona tu color favorito de la lista de colores válidos:")
        for i, color in enumerate(colores_validos, 1):
            print(f"{i}. {color}")
        
        respuesta = input("Escribe el número del color favorito de la lista o escribe 'fin' para terminar la votación: ").strip().lower()
        if respuesta == "fin":
            break
        
        # Verificar que la respuesta sea válida
        try:
            respuesta_numero = int(respuesta)
            if 1 <= respuesta_numero <= len(colores_validos):
                votos.append(colores_validos[respuesta_numero - 1])
            else:
                print("Opción inválida, por favor selecciona un número dentro de la lista.")
        except ValueError:
            print("Por favor ingresa un número válido o 'fin' para terminar.")   
    return votos

def mostrar_resultados(votos):
    contador_votos = Counter(votos) 
    resultados_ordenados = sorted(contador_votos.items(), key=lambda x: x[1], reverse=True)
    
    print("\nResultados de la votación ordenados del mayor a menor en votos recibidos:")
    for color, cantidad in resultados_ordenados:
        print(f"{color}: {cantidad} voto(s)")

if __name__ == "__main__":
    colores_validos = obtener_colores_validos()
    votos = votar(colores_validos)
    mostrar_resultados(votos)
