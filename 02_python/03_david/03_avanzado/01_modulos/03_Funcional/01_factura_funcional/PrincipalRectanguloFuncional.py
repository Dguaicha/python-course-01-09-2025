from base.RectanguloFuncional import RectanguloFuncional
if __name__ == "__main__":
    print('------------------- RECTANGULO FUNCIONAL -----------------')
    # Destructuring
    calcularArea, calcularPerimetro, mostrarResultados, getArea, getPerimetro = RectanguloFuncional(5,7) 

    calcularArea()
    calcularPerimetro()
    mostrarResultados()

    print(getArea())
    print(getPerimetro())