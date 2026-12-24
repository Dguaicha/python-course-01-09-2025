from base.Figura import Figura

class Rectangulo(Figura):
    lado=0.0
    alto=0.0

    def __init__(self,ladox,altox):
        super().__init__()
        self.lado = ladox
        self.alto =altox

    def calcularPerimetro(self):
        self.perimetro = 2*self.lado + 2* self.alto

    def calcularArea(self):
        self.area = self.lado * self.alto    