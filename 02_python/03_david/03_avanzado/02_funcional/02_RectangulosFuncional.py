class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

def RectangulosFuncional():
    rectangulos = []
    rectangulo1 = None

    def generarNuevoRectanguloF(base, altura):
        nonlocal rectangulo1

        rectangulo1 = Rectangulo(base, altura)

        rectangulos.append(rectangulo1)

    def imprimirRectangulosF():
        print('------------------- IMPRIMIR RECTANGULOS -----------------')
        print(type(rectangulos))

        for rectangulox in rectangulos:
            area = rectangulox.area()
            perimetro = rectangulox.perimetro()
            print(f'Base= {rectangulox.base} Altura= {rectangulox.altura} Area= {area} Perimetro= {perimetro}')

    return [generarNuevoRectanguloF, imprimirRectangulosF]
  
if __name__ == "__main__":
    
    generarNuevoRectangulo, imprimirRectangulos = RectangulosFuncional()

    generarNuevoRectangulo(4, 5)
    generarNuevoRectangulo(7, 3)
    generarNuevoRectangulo(6, 8)

    imprimirRectangulos()