import matplotlib.pyplot as plt


def generarGraficoBarra():
    paises = ['Venezuela','Colombia','Ecuador','Peru']
    poblacion = [30,35,15,40]

    plt.bar(paises,poblacion)
    plt.show()

def generarGraficoPastel():
    paises = ['Venezuela','Colombia','Ecuador','Peru']
    poblacion = [30,35,15,40]

    plt.pie(poblacion,labels=paises)
    plt.show()


if __name__ == "__main__":
    generarGraficoBarra()

    # generarGraficoPastel()