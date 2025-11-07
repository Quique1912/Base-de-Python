def datos():
    name = input("Introduce tu nombre: ")
    age = input("Introduce tu edad: ")
    address = input("Introduce tu direcccion: ")
    telf = input("Introduce tu telefono: ")
    datos = {"name": name, "age": age, "address": address, "telefono": telf}


    return f"Tu nombre es {datos['name']}, tu edad es {datos['age']}, tu direccion es {datos['address']} y tu telefono es {datos['telefono']}"

print(datos())
