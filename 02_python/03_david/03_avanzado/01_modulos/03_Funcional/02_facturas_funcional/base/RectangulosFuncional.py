from base.Rectangulo import Rectangulo

def RectangulosFuncional():

    # Lista Rectangulos
    rectangulos = []
    rectangulo1 = None

    def generarNuevoRectanguloF(basex,alturax):
        nonlocal rectangulo1

        #print('------------------- RECTANGULO 1 -----------------')
        rectangulo1 = Rectangulo(basex,alturax) 

        area = rectangulo1.CalcularArea()
        perimetro = rectangulo1.CalcularPerimetro()

        print(f'Area: {area}')
        print(f'Perimetro: {perimetro}')

        rectangulos.append(rectangulo1)

    def imprimirRectangulosF():
        print('------------------- IMPRIMIR RECTANGULOS -----------------')
        print(type(rectangulos))

        for rectangulox in rectangulos:
            print(f'Base: {rectangulox.base}, Altura: {rectangulox.altura}, Area: {rectangulox.area}, Perimetro: {rectangulox.perimetro}')


    return [generarNuevoRectanguloF,imprimirRectangulosF]