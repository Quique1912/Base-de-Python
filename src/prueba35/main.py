def reprobed_subjects():
    subjects = ["Matematicas", "Quimica", "Fisica", "Historia", "Lengua"]
    notas = []
    for subject in subjects:
        nota = int(input(f"Introduce la nota de {subject}: "))
        if nota < 5:
            notas.append(subject)
        
        
    return notas

print(reprobed_subjects())