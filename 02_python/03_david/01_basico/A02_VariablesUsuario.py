if __name__ == "__main__":
  
    """
    Primer Programa Python:
    Tab 
    Variables
    """

    # nombre = valor
    # Declarar Variables

    lado = 0.0
    alto = 0.0
    area = 0
    perimetro = 0.0

    # Asignar Valores Variables

    lado = input('Ingrese Lado:')
    alto = input('Ingrese Alto:')

    lado = float(lado)
    alto = float(alto)

    area = lado * alto
    perimetro = 2 * (lado + alto)

    # Imprimir Resultados
    # cantidad = 'Valores'

    print(type(lado))
    print(type(alto))
    print(type(area))
    print(type(perimetro))

    print('Lado = ',lado,' Alto =',alto,' Area =',area,' Perimetro =',perimetro)  
    
