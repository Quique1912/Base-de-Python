con = "contrasinal"
entrada = input("Introduce unha contrasinal: ")
while con != entrada:
    nueva_entrada = input("Contrasinal incorrecta, introduce otra vez")
    if con == nueva_entrada:
        print("Contrasinal correcta")
        break
    
else:
    print("Contrasinal correcta")   
