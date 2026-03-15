class GarajeServicio:

    def __init__(self):
        self.lista_vehiculos = []

    def agregar(self, vehiculo):
        self.lista_vehiculos.append(vehiculo)

    def obtener(self):
        return self.lista_vehiculos