# Función que devolve o cociente e o resto empaquetados nunha tupla
def dividir(dividendo, divisor):
    cociente = dividendo // divisor
    resto = dividendo % divisor
    return (cociente, resto)

# Programa principal
n = int(input("Introduce o dividendo (número enteiro): "))
m = int(input("Introduce o divisor (número enteiro): "))

# Chamada á función e recollida da tupla
resultado = dividir(n, m)

# Acceso aos elementos da tupla
cociente = resultado[0]
resto = resultado[1]

# Mostrar o resultado por pantalla
print(f"{n} entre {m} dá un cociente {cociente} e un resto {resto}")
