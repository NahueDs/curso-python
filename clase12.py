print("=== Registro de Cliente ===")

nombre = ""
apellido = ""
mail = ""

try:
    nombre = input("Ingrese su nombre: ").strip()
    apellido = input("Ingrese su apellido: ").strip()
    mail = input("Ingrese su mail: ").strip()

    # ---- VALIDACIONES ----
    if nombre == "":
        raise ValueError("El nombre no puede estar vacío.")
    if apellido == "":
        raise ValueError("El apellido no puede estar vacío.")
    if "@" not in mail or mail.startswith("@") or mail.endswith("@"):
        raise ValueError("El correo electrónico no es válido.")

    # ---- VERIFICAR SI YA EXISTE ----
    try:
        with open("clientes.txt", "r") as archivo:
            for linea in archivo:
                if linea.strip() == f"{nombre},{apellido},{mail}":
                    print("\n⚠ El cliente ya existe en el archivo.")
                    raise SystemExit  # corta la ejecución sin error feo
    except FileNotFoundError:
        # si no existe el archivo, no pasa nada (se creará)
        pass

    # ---- GUARDAR CLIENTE ----
    try:
        with open("clientes.txt", "a") as archivo:
            archivo.write(f"{nombre},{apellido},{mail}\n")

        print("\nCliente registrado exitosamente.")

    except Exception:
        print("\nError: No se pudo guardar el cliente.")
        print("Verifique los permisos del archivo.")

except ValueError as error:
    print(f"\nError en los datos: {error}")