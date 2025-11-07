def cesta_compra():
    cesta = {}

    while True:
        artigo = input("Introduce un artigo (ou 'fin' para terminar): ").strip()
        if artigo.lower() == "fin":
            break

        while True:
            try:
                prezo = float(input(f"Introduce o prezo de {artigo}: "))
                if prezo < 0:
                    print("O prezo non pode ser negativo.")
                else:
                    break
            except ValueError:
                print("Introduce un número válido.")

        cesta[artigo] = prezo

    print("\nLista da compra")
    print(f"{'Artigo':<15} {'Prezo (€)':>10}")
    print("-" * 26)
    total = 0
    for artigo, prezo in cesta.items():
        print(f"{artigo:<15} {prezo:>10.2f}")
        total += prezo

    print("-" * 26)
    print(f"{'Total':<15} {total:>10.2f}")

cesta_compra()
