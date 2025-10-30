def sumar(can1, can2):
    total = 0
    total_payasos = (can1 * 112)/1000
    total_munecas = (can2 * 75)/1000
    total = total_payasos + total_munecas
    return total

print(sumar(19, 12))
