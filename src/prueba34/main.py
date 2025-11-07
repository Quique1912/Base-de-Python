def inversa():
    lista = []
    for i in range(1, 11):
        lista.append(i)
        lista_inversa = reversed(lista)
        resultado = ",".join(str(i)for i in lista_inversa)
    return resultado

print(inversa())