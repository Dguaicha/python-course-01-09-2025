def generarXs():
    """
    inicio
    fin
    paso
    """

    for x in range(5,55,5):

        print(x)

def generarYs():
    """
    inicio
    fin
    paso
    """

    y=0

    for x in range(5,55,5):
        y = 5*x + 10
        print(y)


def generarXYs():
    """
    inicio
    fin
    paso
    """

    y=0

    for x in range(5,55,5):
        y = 5*x + 10
        print(x,y)



if __name__ == "__main__":

    #generarXs()

    #generarYs()

    generarXYs()