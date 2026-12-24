class Rectangulo:
  
    base = 0
    altura = 0  
    area=0
    perimetro=0
    
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def CalcularArea(self):
        self.area = self.base * self.altura
        return self.area

    def CalcularPerimetro(self):
        self.perimetro = 2 * (self.base + self.altura)
        return self.perimetro
