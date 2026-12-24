from base.Figura import Rectangulo

if __name__ == "__main__":
  
    rectangulos = []

    print('------------------- RECTANGULO 1 -----------------'  )
    rectangulo1 = Rectangulo(10,5)
    area1 = rectangulo1.CalcularArea()
    perimetro1 = rectangulo1.CalcularPerimetro()
    print(f'Area = {area1} Perimetro = {perimetro1}')
    rectangulos.append(rectangulo1)
    
    print('------------------- RECTANGULO 2 -----------------'  )
    rectangulo2 = Rectangulo(20,10) 
    area2 = rectangulo2.CalcularArea()
    perimetro2 = rectangulo2.CalcularPerimetro()
    print(f'Area = {area2} Perimetro = {perimetro2}')
    rectangulos.append(rectangulo2)
    
    print('------------------- IMPRIMIR RECTANGULOS -----------------'  )
    for rectangulox in rectangulos:
        print(f'Base = {rectangulox.base} Altura = {rectangulox.altura} Area = {rectangulox.area} Perimetro = {rectangulox.perimetro}') 
    print(type(rectangulos))
    print(rectangulos)
