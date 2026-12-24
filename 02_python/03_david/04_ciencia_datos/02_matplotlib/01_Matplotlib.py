import matplotlib.pyplot as plt

def ejecutarFuncionConstante():
    print('-------------- Constante y = 25 --------------')

    xs = [x for x in range(5,55,5)]
    ys = [ 25 for x in range(5,55,5)]

    plt.plot(xs,ys)
    plt.show()

def ejecutarFuncionLineal():
    print('-------------- Lineal ( y = 5x + 10) --------------')

    xs = [x for x in range(5,55,5)]
    ys = [ 5*x + 10 for x in range(5,55,5)]

    plt.plot(xs,ys)
    plt.show()

def ejecutarFuncionCuadratica():
    print('-------------- Lineal ( y = 3x**2 + 5) --------------')

    xs = [x for x in range(-55,55,5)]
    ys = [ 3*x*x + 5 for x in range(-55,55,5)]

    plt.plot(xs,ys)
    plt.show()


if __name__ == "__main__":

    # ejecutarFuncionConstante()

    # ejecutarFuncionLineal()

    ejecutarFuncionCuadratica()