materias = ["Matemáticas", "Física", "Química", "Historia", "Lingua"]
notas = []

for materia in materias:
    nota = input(f"Introduce tu nota en {materia}: ")
    notas.append(nota)

for i in range(len(materias)):
    print(f"Tu nota en {materias[i]} es {notas[i]}") 


