class Nodo:
    def __init__(self, pregunta, si=None, no=None):
        self.pregunta = pregunta
        self.si = si
        self.no = no

    def es_hoja(self):
        return self.si is None and self.no is None


def jugar(nodo, contador):
    if nodo.es_hoja():
        respuesta = input(f"¿Estás pensando en {nodo.pregunta}? (si/no): ").lower()

        if respuesta == "si":
            print("¡Adiviné! 😎")
        else:
            nuevo = input("¿Qué estabas pensando?: ")
            pregunta = input(f"Dame una pregunta que diferencie {nuevo} de {nodo.pregunta}: ")
            resp = input(f"Para {nuevo}, la respuesta es (si/no): ").lower()

            antigua_respuesta = nodo.pregunta
            nodo.pregunta = pregunta

            if resp == "si":
                nodo.si = Nodo(nuevo)
                nodo.no = Nodo(antigua_respuesta)
            else:
                nodo.si = Nodo(antigua_respuesta)
                nodo.no = Nodo(nuevo)

            print("He aprendido algo nuevo 🤓")

        return contador

    contador += 1
    respuesta = input(nodo.pregunta + " (si/no): ").lower()

    if respuesta == "si":
        return jugar(nodo.si, contador)
    else:
        return jugar(nodo.no, contador)