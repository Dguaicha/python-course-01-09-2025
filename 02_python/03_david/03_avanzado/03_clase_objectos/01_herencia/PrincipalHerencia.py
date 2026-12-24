from tipo.Cuadrado import Cuadrado
from tipo.Rectangulo import Rectangulo

def mostrarFiguras(figurasx):

    for figurax in figurasx:
        figurax.mostrarResultados()


if __name__ == "__main__":
    
    figuras = []

    print('------------------- CUADRADO ----------------')

    cuadrado1 = Cuadrado(15)

    cuadrado1.calcularPerimetro()
    cuadrado1.calcularArea()

    cuadrado1.mostrarResultados()

    print(type(cuadrado1))

    figuras.append(cuadrado1)

    print('------------------- RECTANGULO ----------------')

    rectangulo1 = Rectangulo(6,9)

    rectangulo1.calcularPerimetro()
    rectangulo1.calcularArea()

    rectangulo1.mostrarResultados()

    print(type(rectangulo1))

    figuras.append(rectangulo1)

    print('------------------- FIGURAS ----------------')
    mostrarFiguras(figuras)