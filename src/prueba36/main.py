def divisa():
    divisas = {"Euro": "€", "Dollar": "$", "Libra": "£", "Yen": "¥"}

    entrada = input("Introduce una divisa: ")
    entrada[0].upper()

    if entrada in divisas:
        return divisas[entrada]
    else:
        return "La divisa no esta en el diccionario"
print(divisa())
    