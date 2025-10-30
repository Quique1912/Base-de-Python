weight = int(input("Introduce tu peso: "))
height = int(input("Introduce tu altura: "))
imc = round(weight/(height/100)**2, 2)
print(f"Tu imc es {imc}")