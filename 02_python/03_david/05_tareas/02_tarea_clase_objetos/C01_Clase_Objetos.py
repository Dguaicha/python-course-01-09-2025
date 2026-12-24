"""
============== RECTANGULO ============
lado
alto

perimetro
area

Path: python_09-01_2025\02_python\01_instructor\03_avanzado\C01_Clase_Objetos.py

Tips:
    * Variables minuscula
"""

class Figura:
  
    id=0
    figura=''
    lado=0
    alto=0
    perimetro=0
    area=0


    def __init__(self, lado, alto, figura):
        self.lado = lado
        self.alto = alto
        self.figura = figura

    def CalcularPerimetro(self):
        return 2 * (self.lado + self.alto)

    def CalcularArea(self):
        return self.lado * self.alto
      
    def MostrarResultados(self):
        print("Figura:", self.figura)
        print("Lado:", self.lado)
        print("Alto:", self.alto)
        print("Perimetro:", self.CalcularPerimetro())
        print("Area:", self.CalcularArea())
        
if __name__ == "__main__":

    figura1 = Figura(5, 10, "Rectangulo")
    figura1.MostrarResultados()
    
    figura2 = Figura(5, 5, "cuadrado")
    figura2.MostrarResultados() 
    
    figura3 = Figura(5, 10, "triangulo")
    figura3.MostrarResultados()

    figura4 = Figura(5, 10, "paralelogramo")
    figura4.MostrarResultados()
    
    figuras = []

    figuras.append(figura1)
    figuras.append(figura2)
    figuras.append(figura3)
    figuras.append(figura4)

    for figura in figuras:
        figura.MostrarResultados()
