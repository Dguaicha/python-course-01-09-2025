def calcular(tipo, base, altura):
    resultado=0.0

    if tipo == "area":
        resultado = base * altura
    elif tipo == "perimetro":
        resultado = 2 * (base + altura)

    return resultado
  
if __name__ == "__main__":
    area = calcular("area", 10, 20)
    print(f"Area: {area}")

    perimetro = calcular("perimetro", 10, 20)
    print(f"Perimetro: {perimetro}")
