from base.Figura import Figura

class Cuadrado(Figura):
    
    lado=0.0
  
    def __init__(self,ladox):
        super().__init__()
        self.lado = ladox
        
    def calcularPerimetro(self):
        self.perimetro = 4*self.lado

    def calcularArea(self):
        self.area = self.lado * self.lado 