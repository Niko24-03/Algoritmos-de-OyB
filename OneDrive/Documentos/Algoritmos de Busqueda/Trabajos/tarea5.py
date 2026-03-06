import pyttsx3

class Distancia:
    def __init__(self, km, metros):
        self.km = km
        self.metros = metros

    def en_km(self):
        return self.km + self.metros / 1000


class Tiempo:
    def __init__(self, horas, minutos):
        self.horas = horas
        self.minutos = minutos

    def en_horas(self):
        return self.horas + self.minutos / 60


def numero_a_texto(n):
    unidades = ["CERO","UNO","DOS","TRES","CUATRO","CINCO","SEIS","SIETE","OCHO","NUEVE",
                "DIEZ","ONCE","DOCE","TRECE","CATORCE","QUINCE","DIECISEIS","DIECISIETE",
                "DIECIOCHO","DIECINUEVE","VEINTE","VEINTIUNO","VEINTIDOS","VEINTITRES",
                "VEINTICUATRO","VEINTICINCO","VEINTISEIS","VEINTISIETE","VEINTIOCHO","VEINTINUEVE"]

    if n < 30:
        return unidades[n]
    elif n < 40:
        return "TREINTA Y " + numero_a_texto(n-30)
    elif n < 50:
        return "CUARENTA Y " + numero_a_texto(n-40)
    elif n < 60:
        return "CINCUENTA Y " + numero_a_texto(n-50)
    else:
        return str(n)


def main():
    km = int(input("Kilometros: "))
    mts = int(input("Metros: "))
    hrs = int(input("Horas: "))
    mins = int(input("Minutos: "))

    d = Distancia(km, mts)
    t = Tiempo(hrs, mins)

    velocidad = d.en_km() / t.en_horas()

    texto = (
        f"{numero_a_texto(km)} KILOMETROS CON "
        f"{numero_a_texto(mts)} METROS EN UN TIEMPO DE "
        f"{numero_a_texto(hrs)} HORAS "
        f"{numero_a_texto(mins)} MINUTOS"
    )

    print(texto)
    print(f"Velocidad: {velocidad:.2f} km/h")

    engine = pyttsx3.init()
    engine.say(texto)
    engine.runAndWait()


if __name__ == "__main__":
    main()