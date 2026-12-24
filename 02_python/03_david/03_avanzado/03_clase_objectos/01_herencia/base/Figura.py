class Figura:
    perimetro=0.0
    area=0.0

    def __init__(self):
        self.perimetro = 0.0
        self.area = 0.0

    def mostrarResultados(self):
        print(f'Perimetro = {self.perimetro} Area = {self.area}')