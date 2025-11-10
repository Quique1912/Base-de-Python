import cowsay

def e_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

numero = int(input("Introduce un número: "))

if e_primo(numero):
    mensaxe = f"O número {numero} é primo"
else:
    mensaxe = f"O número {numero} non é primo"

cowsay.cow(mensaxe)
