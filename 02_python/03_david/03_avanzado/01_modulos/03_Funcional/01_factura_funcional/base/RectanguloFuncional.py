def RectanguloFuncional(base, altura):
    area = 0
    perimetro = 0
    base=0
    altura=0  

    def calcularArea():
        nonlocal area
        area = base * altura

    def calcularPerimetro():
        nonlocal perimetro
        perimetro = 2 * (base + altura)

    def mostrarResultados():
        print(f'Base: {base}')
        print(f'Altura: {altura}')
        print(f'Area: {area}')
        print(f'Perimetro: {perimetro}')

    def getArea():
        return area

    def getPerimetro():
        return perimetro

    return [calcularArea, calcularPerimetro, mostrarResultados, getArea, getPerimetro]