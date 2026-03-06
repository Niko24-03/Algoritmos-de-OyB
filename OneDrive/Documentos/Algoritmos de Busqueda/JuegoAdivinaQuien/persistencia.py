import json
from arbol import Nodo


def nodo_a_dict(nodo):
    if nodo.es_hoja():
        return {"pregunta": nodo.pregunta}

    return {
        "pregunta": nodo.pregunta,
        "si": nodo_a_dict(nodo.si),
        "no": nodo_a_dict(nodo.no)
    }


def dict_a_nodo(data):
    if "si" not in data:
        return Nodo(data["pregunta"])

    return Nodo(
        data["pregunta"],
        dict_a_nodo(data["si"]),
        dict_a_nodo(data["no"])
    )


def guardar_arbol(arbol):
    with open("arbol.json", "w") as archivo:
        json.dump(nodo_a_dict(arbol), archivo, indent=4)


def cargar_arbol():
    try:
        with open("arbol.json", "r") as archivo:
            data = json.load(archivo)
            return dict_a_nodo(data)

    except FileNotFoundError:

        # Árbol inicial SOLO de animales
        return Nodo("¿Es un animal vertebrado?",
            Nodo("¿Es un mamífero?",
                Nodo("¿Es doméstico?",
                    Nodo("¿Ladra?",
                        Nodo("Perro"),
                        Nodo("Gato")
                    ),
                    Nodo("¿Es muy grande?",
                        Nodo("Elefante"),
                        Nodo("León")
                    )
                ),
                Nodo("¿Puede volar?",
                    Nodo("Águila"),
                    Nodo("¿Vive en el agua?",
                        Nodo("Tiburón"),
                        Nodo("Serpiente")
                    )
                )
            ),
            Nodo("¿Tiene muchas patas?",
                Nodo("Araña"),
                Nodo("¿Es muy pequeño?",
                    Nodo("Hormiga"),
                    Nodo("Gusano")
                )
            )
        )