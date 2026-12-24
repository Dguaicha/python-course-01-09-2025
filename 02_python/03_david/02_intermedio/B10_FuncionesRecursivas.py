# Factorial
# 3! = 3*2*1 = 6
# 4! = 4*3*2*1 = 24
# 5! = 5*4*3*2*1 = 120

def ejecutarFactorialDe(valor1):
    
    if valor1 == 1:
        return 1
    else:
        return valor1 * ejecutarFactorialDe(valor1 -1)


if __name__ == "__main__":
    
    resultado3= ejecutarFactorialDe(3)
    print(resultado3)

    resultado4= ejecutarFactorialDe(4)
    print(resultado4)

    resultado5= ejecutarFactorialDe(5)
    print(resultado5)