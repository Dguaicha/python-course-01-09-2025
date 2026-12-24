def generarXsBreak():

    for x in range(5,55,5):

        print(x)

        if x == 25:
            break

        x = x +5

    print('For Range')


def generarXsContinue():

    for x in range(5,55,5):

        if x == 25:
            continue

        print(x)

        if x == 25:
            break

        x = x +5

    print('For Range')

if __name__ == "__main__":
    
    # generarXsBreak()

    generarXsContinue()