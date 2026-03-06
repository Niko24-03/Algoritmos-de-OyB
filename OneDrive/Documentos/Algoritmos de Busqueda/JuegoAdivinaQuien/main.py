from arbol import jugar
from persistencia import cargar_arbol, guardar_arbol


def main():
    arbol = cargar_arbol()

    print("===== JUEGO ADIVINA QUIÉN =====")

    while True:
        print("\nPiensa en algo...")
        
        contador_preguntas = jugar(arbol, 0)

        print(f"\nNúmero de preguntas realizadas: {contador_preguntas}")

        repetir = input("\n¿Quieres jugar otra vez? (si/no): ").lower()
        if repetir != "si":
            break

    guardar_arbol(arbol)
    print("\nProgreso guardado correctamente. ¡Hasta luego!")


if __name__ == "__main__":
    main()