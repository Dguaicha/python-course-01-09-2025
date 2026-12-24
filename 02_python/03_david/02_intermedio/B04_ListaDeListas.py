if __name__ == "__main__":
  
    print('------------------ RECTANGULO ----------------------')

    Rectangulos = []

    RectanguloInfo = ['b', 'a', 'a', 'p']
    Rectangulos.append(RectanguloInfo)

    Rectangulo1 = [2.0,3.0,0.0,0.0]
    Rectangulos.append(Rectangulo1)

    Rectangulo2 = [2.0,4.0,0.0,0.0]
    Rectangulos.append(Rectangulo2)

    Rectangulo3 = [3.0,5.0,0.0,0.0]
    Rectangulos.append(Rectangulo3)

    # Calcular Area y Perimetro

    for Rectangulox in Rectangulos[1:]:
        Rectangulox[2] = Rectangulox[0] * Rectangulox[1]
        Rectangulox[3] = 2 * (Rectangulox[0] + Rectangulox[1])
        
    for Rectangulox in Rectangulos:
        print(Rectangulox)
    