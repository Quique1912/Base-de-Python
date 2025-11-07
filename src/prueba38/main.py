def fruta():
    fruits = {"Platano": 1.35, "Maza": 0.80, "Pera": 0.85, "Naranja": 0.70}

    fruta = input("Introduce una fruta: ")
    peso = float(input("Introduce los kilos a comprar: "))
    if fruta in fruits:
        resultado = peso * fruits[fruta]
        return f"La cantidad a pagar es {resultado} €"
    else:
        return "Esa fruta no esta en el diccionario"


print(fruta())