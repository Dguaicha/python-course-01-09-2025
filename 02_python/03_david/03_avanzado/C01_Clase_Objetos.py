class Rectangulo:

  id = 0
  base = 0.0
  altura = 0.0
  area = 0.0
  perimetro = 0.0

  # Constructor
  def __init__(self, idx, basex, alturax):
    self.id = idx
    self.base = basex
    self.altura = alturax
    self.area = 0.0
    self.perimetro = 0.0

  def calcularArea(self):
    self.area = self.base * self.altura

  def calcularPerimetro(self):
    self.perimetro = 2 * (self.base + self.altura)

  def mostrarResultados(self):
    print(f'Rectangulo {self.id}: Base = {self.base}, Altura = {self.altura}, area = {self.area}, Perimetro = {self.perimetro}')


if __name__ == "__main__":
  # Lista de Rectangulos
  rectangulos = []

  # Rectangulo 1
  print('------------------- RECTaNGULO 1 -----------------')
  rect1 = Rectangulo(1, 5.0, 3.0)
  rect1.calcularArea()
  rect1.calcularPerimetro()
  rect1.mostrarResultados()
  rectangulos.append(rect1)

  # Rectangulo 2
  print('------------------- RECTaNGULO 2 -----------------')
  rect2 = Rectangulo(2, 7.5, 2.5)
  rect2.calcularArea()
  rect2.calcularPerimetro()
  rect2.mostrarResultados()
  rectangulos.append(rect2)

  # Rectangulo 3
  print('------------------- RECTaNGULO 3 -----------------')
  rect3 = Rectangulo(3, 4.0, 6.0)
  print(type(rect3))
  rect3.calcularArea()
  rect3.calcularPerimetro()
  rect3.mostrarResultados()
  rectangulos.append(rect3)

  print('------------------- IMPRIMIR RECTaNGULOS -----------------')
  print(type(rectangulos))

  for rect in rectangulos:
    rect.mostrarResultados()
