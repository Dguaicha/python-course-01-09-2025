def RectanguloFuncional(base, altura):

    # Variables internas
    area = 0
    perimetro = 0
    base = base
    altura = altura
    
    def calcularArea():
        nonlocal area
        area = base * altura

    def calcularPerimetro():
        nonlocal perimetro
        perimetro = 2 * (base + altura)

    def mostrarResultados():
        print(f'Area: {area}')
        print(f'Perimetro: {perimetro}')

    def getArea():
        return area

    def getPerimetro():
        return perimetro

    return [calcularArea, calcularPerimetro, mostrarResultados, getArea, getPerimetro]

if __name__ == "__main__":
    print('------------------- RECTANGULO FUNCIONAL -----------------')
    # Destructuring
    calcularArea, calcularPerimetro, mostrarResultados, getArea, getPerimetro = RectanguloFuncional(5, 7)

    calcularArea()
    calcularPerimetro()

    mostrarResultados()

    print(getArea())
    print(getPerimetro())