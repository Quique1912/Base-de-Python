num = int(input("Introduce un numero: "))
for i in range(2, int(num**0.5) +1):
    if num % i == 0:
        print(f"{num} no es primo")
    else:
        print(f"{num} es primo")