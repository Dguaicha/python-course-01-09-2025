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
    area = 0.0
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
    mensaje = ''
    if area >=40:
        mensaje = 'SI Es Grande'
    else:
        mensaje = 'NO Es Grande'
    print(mensaje)
    
    # TERNARIO
    # variable se guarda
    mensaje = 'SI Es Grande' if area >= 40 else 'NO Es Grande'
    print(mensaje)
    
    # Match = switch java,js
    # Valores Exactos
    # LMRJVSD 
    
    codigo_dia='L'
    descripcion_dia='Lunes'

    match codigo_dia:
        case 'L':
            descripcion_dia = 'Lunes'
        case 'M':
            descripcion_dia = 'Martes'
        case 'X':
            descripcion_dia = 'Miercoles'
        case 'J':
            descripcion_dia = 'Jueves'
        case 'V':
            descripcion_dia = 'Viernes'
        case 'S':
            descripcion_dia = 'Sabado'
        case _:
            descripcion_dia = 'Dia Invalido'

    print(descripcion_dia)