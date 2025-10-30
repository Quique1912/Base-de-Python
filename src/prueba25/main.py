def factorial():
    n = int(input("Introduce un numero entero: "))
    resultado = 1
    for i in range(1, n+1):
        resultado*=i
    return resultado

print(factorial())