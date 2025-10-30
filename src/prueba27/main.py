def iva(can, por=21):
    resultado = 0
    total = 0
    if not por:
        resultado = can*por/100
        total = can + resultado
    else:
        resultado = can*por/100
        total = can + resultado

    return total

print(iva(100, 10))
print(iva(100))