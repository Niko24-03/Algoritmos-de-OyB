import tkinter as tk
from tkinter import messagebox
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
        return "TREINTA Y " + numero_a_texto(n - 30)
    elif n < 50:
        return "CUARENTA Y " + numero_a_texto(n - 40)
    elif n < 60:
        return "CINCUENTA Y " + numero_a_texto(n - 50)
    else:
        return str(n)




def calcular():
    try:
        km = int(entry_km.get())
        mts = int(entry_mts.get())
        hrs = int(entry_hrs.get())
        mins = int(entry_min.get())

        d = Distancia(km, mts)
        t = Tiempo(hrs, mins)

        if t.en_horas() == 0:
            messagebox.showerror("Error", "El tiempo no puede ser 0")
            return

        velocidad = d.en_km() / t.en_horas()

        texto = (
            f"{numero_a_texto(km)} KILOMETROS CON "
            f"{numero_a_texto(mts)} METROS EN UN TIEMPO DE "
            f"{numero_a_texto(hrs)} HORAS "
            f"{numero_a_texto(mins)} MINUTOS"
        )

        lbl_texto.config(text=texto)
        lbl_velocidad.config(text=f"Velocidad: {velocidad:.2f} km/h")

        engine = pyttsx3.init()
        engine.say(texto)
        engine.runAndWait()

    except ValueError:
        messagebox.showerror("Error", "Ingresa solo números")




ventana = tk.Tk()
ventana.title("Velocidad con Voz")
ventana.geometry("500x300")

tk.Label(ventana, text="Kilómetros:").grid(row=0, column=0)
entry_km = tk.Entry(ventana)
entry_km.grid(row=0, column=1)

tk.Label(ventana, text="Metros:").grid(row=1, column=0)
entry_mts = tk.Entry(ventana)
entry_mts.grid(row=1, column=1)

tk.Label(ventana, text="Horas:").grid(row=2, column=0)
entry_hrs = tk.Entry(ventana)
entry_hrs.grid(row=2, column=1)

tk.Label(ventana, text="Minutos:").grid(row=3, column=0)
entry_min = tk.Entry(ventana)
entry_min.grid(row=3, column=1)

btn = tk.Button(ventana, text="Calcular y Hablar", command=calcular)
btn.grid(row=4, column=0, columnspan=2, pady=10)

lbl_texto = tk.Label(ventana, text="", wraplength=450)
lbl_texto.grid(row=5, column=0, columnspan=2)

lbl_velocidad = tk.Label(ventana, text="")
lbl_velocidad.grid(row=6, column=0, columnspan=2)

ventana.mainloop()