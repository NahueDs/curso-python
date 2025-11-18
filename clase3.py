nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
email = input("Ingrese su email: ")
edad = int(input("Ingrese su edad: "))


if nombre == "" or apellido == "" or email == "" or edad < 18:
    if nombre == "":
        print("El nombre no debe estar vacio")     
    if apellido == "":
        print("El apellido no debe estar vacio")
    if email == "":
        print("El mail no debe estar vacio")
    if edad < 18:
        print("Debes ser mayor de edad")
else:
    print("Tu informacion es:")
    print("Nombre: ", nombre)
    print("Apellido: ", apellido)
    print("Email: ", email)
    print("Edad: ", edad)

print("Fin del programa")