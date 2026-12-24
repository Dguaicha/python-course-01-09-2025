def sumar(x,y):
    z = x + y

    return z


if __name__ == "__main__":
    
    resultado = sumar(7,8)
    print(resultado)

    # nombre = labmda (funcion)

    sumar2 = lambda x,y : x+y

    resultado2 = sumar2(4,8)
    
    print(resultado2)

    sumar3 = lambda x,y,z : x+y+z

    resultado3 = sumar3(4,8,6)
    
    print(resultado3)