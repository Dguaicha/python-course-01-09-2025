if __name__ == "__main__":
    # Set --> No admite repetidos

    valores1 = {1,2,3,4,5,6,7,8,9,10,1,1,1}

    valores1.add(2)
    valores1.add(2)
    valores1.add(2)

    valores1.add(11)

    print(type(valores1))

    print(valores1)

    #valores1[0]= 100

    numeros2 = [51,52,53,54,55,56,57,58,59,60,51,52,53]
    print(numeros2)

    #valores2 = set(numeros2)
    #print(valores2)
    
    numeros2 = set(numeros2)
    print(numeros2)