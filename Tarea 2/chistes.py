import requests
import time

chistes_contados = set()

def obtener_chiste():
    url = "https://v2.jokeapi.dev/joke/Any?lang=es&type=twopart" 
    while True:  
        respuesta = requests.get(url)
        if respuesta.status_code == 200:
            chiste = respuesta.json()
            chiste_texto = (chiste["setup"], chiste["delivery"])

            if chiste_texto not in chistes_contados:  
                chistes_contados.add(chiste_texto)
                return chiste_texto

def contador_regresivo(segundos):
    for i in range(segundos, 0, -1):
        print(f"... {i} ...")
        time.sleep(1)

def contar_chiste():
    while True:  
        setup, remate = obtener_chiste()
        print("\n😂 ¿Listo para un chiste? Ahí va...\n")
        print(setup)
        contador_regresivo(5)  # Espera antes del remate
        print(remate)

        # Preguntar si el usuario quiere otro chiste
        otra_vez = input("\n¿Quieres otro chiste? (s/n): ").strip().lower()
        if otra_vez != 's':
            print("\n¡Gracias por reírte un rato! 😆👋")
            break  # Salir del bucle

if __name__ == "__main__":
    contar_chiste()
