def primitiva():
    lista = []
    while len(lista) < 6:
        num = int(input("Introduce el número ganador (entre 1 y 49): "))
        if num < 1 or num > 49:
            print("El numero debe estar entre 1 y 49")
        elif num in lista:
            print("Ese numero ya se ha introducido")
        else:
            lista.append(num)
    lista.sort()
    return lista


        
    


print(primitiva())