nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
email = input("Ingrese su email: ")
edad = int(input("Ingrese su edad: "))

nombre = nombre.title()
apellido = apellido.title()


if email.count("@") != 1 or email.count(" ") > 0 :
    print("Mail incorrecto")
elif nombre == "":
    print("EL nombre no puede estar vacio")
elif apellido == "":
    print("El apellido no puede estar vacio")
else:
    match edad:
        case edad if edad < 15 :
            print(f"Buenas {nombre} {apellido}, clasificacion Niño/a")
        case edad if edad > 15 and edad <= 18:
            print(f"Buenas {nombre} {apellido}, clasificacion Adolesente")
        case edad if edad > 18:
            print(f"Buenas {nombre} {apellido}, clasificacion Adulto/a")
        case _:
            print("Edad ingresada invalida")