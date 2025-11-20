def suma_ata_n(n: int) -> int:
    """Calcula a suma dos enteiros dende 1 ata n usando a fórmula n*(n+1)/2."""
    if n < 0:
        raise ValueError("O número debe ser positivo.")
    return n * (n + 1) // 2  # // para resultado enteiro


if __name__ == "__main__":
    try:
        n = int(input("Introduce un número enteiro positivo: "))
        resultado = suma_ata_n(n)
        print(f"A suma dos enteiros de 1 ata {n} é: {resultado}")
    except ValueError as e:
        print(f"Erro: {e}")
