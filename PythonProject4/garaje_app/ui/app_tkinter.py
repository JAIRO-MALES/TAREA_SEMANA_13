import tkinter as tk
from modelos.vehiculo import Vehiculo
from servicios.garaje_servicio import GarajeServicio


class App:

    def __init__(self, ventana):

        self.servicio = GarajeServicio()

        ventana.title("Garaje")

        # Campos
        tk.Label(ventana, text="Placa").pack()
        self.placa = tk.Entry(ventana)
        self.placa.pack()

        tk.Label(ventana, text="Marca").pack()
        self.marca = tk.Entry(ventana)
        self.marca.pack()

        tk.Label(ventana, text="Propietario").pack()
        self.propietario = tk.Entry(ventana)
        self.propietario.pack()

        # Botones
        tk.Button(ventana, text="Agregar vehículo", command=self.agregar).pack()
        tk.Button(ventana, text="Limpiar", command=self.limpiar).pack()

        # Lista
        self.lista = tk.Listbox(ventana)
        self.lista.pack()

    def agregar(self):

        v = Vehiculo(
            self.placa.get(),
            self.marca.get(),
            self.propietario.get()
        )

        self.servicio.agregar(v)

        self.actualizar_lista()

    def actualizar_lista(self):

        self.lista.delete(0, tk.END)

        for v in self.servicio.obtener():
            texto = v.placa + " - " + v.marca + " - " + v.propietario
            self.lista.insert(tk.END, texto)

    def limpiar(self):

        self.placa.delete(0, tk.END)
        self.marca.delete(0, tk.END)
        self.propietario.delete(0, tk.END)