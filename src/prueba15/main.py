name = input("Introduce tu nombre: ")
sexo = input("Introduce tu sexo: ")
name2 = name[0].upper()
if sexo == "hombre" and name2>"N" or sexo == "mujer" and name2<"M":
    print("Eres del grupo A")
else:
    print("Eres del grupo B")