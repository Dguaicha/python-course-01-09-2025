from base.ModularLocal import asignarValor,procesarCalculos,imprimirResultados  

if __name__ == "__main__":
    # nombre = valor
    # Variable Globales
    # 1) Declarar Variables

    lado = 0
    alto = 0
    perimetro = 0.0
    area = 0.0
    valores = []
    
    valores = asignarValor()
    
    # Destructuring
    lado, alto = valores
    """
    lado=valores[0]
    alto=valores[1]
    """
    #print(valores)
    #print(lado)  
    perimetro,area = procesarCalculos(lado,alto)
    imprimirResultados(lado, alto, perimetro,area)
    # imprimirResultados(lado, alto, perimetro,area)
    # imprimirResultados(lado, alto, perimetro,area)  