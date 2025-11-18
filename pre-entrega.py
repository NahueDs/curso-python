# ========================================
# 🧩 Sistema de Gestión Básica de Productos
# Autor: Nahuel G. De Salvo
# Fecha: 2025-10-17
# Talento Tech - Iniciación con Python
# ========================================

productos = []  # Lista para almacenar los productos como diccionarios

while True:
    print("\n📦 Sistema de Gestión Básica de Productos")
    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Editar producto")
    print("6. Salir")

    opcion = input("Seleccioná una opción: ").strip()

    # -------------------------------------------
    # OPCIÓN 1: AGREGAR PRODUCTO
    # -------------------------------------------
    if opcion == "1":
        print("\n➕ Agregar Producto")

        # Validar nombre
        while True:
            nombre = input("Nombre del producto: ").strip().lower()
            if nombre == "":
                print("⚠️ El nombre no puede estar vacío.")
            else:
                break

        # Validar categoría
        while True:
            categoria = input("Categoría del producto: ").strip().lower()
            if categoria == "":
                print("⚠️ La categoría no puede estar vacía.")
            else:
                break

        # Validar precio
        while True:
            precio = input("Precio (sin centavos): ").strip()
            if not precio.isdigit():
                print("⚠️ Ingresá solo números enteros.")
            else:
                precio = int(precio)
                break

        producto = {"nombre": nombre, "categoria": categoria, "precio": precio}
        productos.append(producto)
        print(f"✅ Producto '{nombre.capitalize()}' agregado correctamente.")

    # -------------------------------------------
    # OPCIÓN 2: MOSTRAR PRODUCTOS (por categoría)
    # -------------------------------------------
    elif opcion == "2":
        print("\n📋 Lista de Productos Registrados:")

        if len(productos) == 0:
            print("⚠️ No hay productos registrados.")
            continue

        # Obtener las categorías disponibles
        categorias = []
        for prod in productos:
            if prod["categoria"] not in categorias:
                categorias.append(prod["categoria"])

        print("\n📂 Categorías disponibles:")
        for i, cat in enumerate(categorias, start=1):
            print(f"{i}. {cat.capitalize()}")

        categoria_opcion = input("Seleccioná una categoría por número: ").strip()
        if not categoria_opcion.isdigit() or int(categoria_opcion) not in range(1, len(categorias) + 1):
            print("⚠️ Opción inválida.")
            continue

        categoria_elegida = categorias[int(categoria_opcion) - 1]
        print(f"\n🗂️ Mostrando productos de la categoría: {categoria_elegida.capitalize()}")

        # Mostrar solo los productos de esa categoría
        encontrados = False
        for i, prod in enumerate(productos, start=1):
            if prod["categoria"] == categoria_elegida:
                print(f"{i}. {prod['nombre'].capitalize()} - ${prod['precio']}")
                encontrados = True

        if not encontrados:
            print("❌ No hay productos en esta categoría.")

    # -------------------------------------------
    # OPCIÓN 3: BUSCAR PRODUCTO (categoría + nombre)
    # -------------------------------------------
    elif opcion == "3":
        print("\n🔎 Buscar Producto")

        if len(productos) == 0:
            print("⚠️ No hay productos registrados para buscar.")
            continue

        # Obtener categorías sin repetir
        categorias = []
        for prod in productos:
            if prod["categoria"] not in categorias:
                categorias.append(prod["categoria"])

        print("\n📂 Categorías disponibles:")
        for i, cat in enumerate(categorias, start=1):
            print(f"{i}. {cat.capitalize()}")

        categoria_buscar = input("Seleccioná una categoría por número: ").strip()
        if not categoria_buscar.isdigit() or int(categoria_buscar) not in range(1, len(categorias) + 1):
            print("⚠️ Opción inválida.")
            continue

        categoria_elegida = categorias[int(categoria_buscar) - 1]
        print(f"\n🗂️ Categoría seleccionada: {categoria_elegida.capitalize()}")

        nombre_buscar = input("Ingresá parte del nombre del producto: ").strip().lower()
        encontrado = False

        for prod in productos:
            if prod["categoria"] == categoria_elegida and nombre_buscar in prod["nombre"]:
                print(f"✅ {prod['nombre'].capitalize()} | "
                      f"Categoría: {prod['categoria'].capitalize()} | "
                      f"Precio: ${prod['precio']}")
                encontrado = True

        if not encontrado:
            print("❌ No se encontraron productos con ese nombre en la categoría seleccionada.")

    # -------------------------------------------
    # OPCIÓN 4: ELIMINAR PRODUCTO
    # -------------------------------------------
    elif opcion == "4":
        print("\n🗑️ Eliminar Producto")

        if len(productos) == 0:
            print("⚠️ No hay productos para eliminar.")
            continue

        for i, prod in enumerate(productos, start=1):
            print(f"{i}. {prod['nombre'].capitalize()} - "
                  f"{prod['categoria'].capitalize()} (${prod['precio']})")

        eliminar = input("Ingresá el número del producto a eliminar: ").strip()

        if eliminar.isdigit():
            indice = int(eliminar) - 1
            if 0 <= indice < len(productos):
                eliminado = productos.pop(indice)
                print(f"✅ Producto '{eliminado['nombre'].capitalize()}' eliminado correctamente.")
            else:
                print("⚠️ Número inválido.")
        else:
            print("⚠️ Debés ingresar un número válido.")

    # -------------------------------------------
    # OPCIÓN 5: EDITAR PRODUCTO
    # -------------------------------------------
    elif opcion == "5":
        print("\n✏️ Editar Producto")

        if len(productos) == 0:
            print("⚠️ No hay productos para editar.")
            continue

        for i, prod in enumerate(productos, start=1):
            print(f"{i}. {prod['nombre'].capitalize()} (${prod['precio']})")

        editar = input("Ingresá el número del producto a editar: ").strip()

        if editar.isdigit():
            indice = int(editar) - 1
            if 0 <= indice < len(productos):
                nuevo_precio = input("Nuevo precio (enter para no cambiar): ").strip()
                nueva_categoria = input("Nueva categoría (enter para no cambiar): ").strip().lower()

                cambios = {}
                if nuevo_precio.isdigit():
                    cambios["precio"] = int(nuevo_precio)
                if nueva_categoria != "":
                    cambios["categoria"] = nueva_categoria

                if cambios:
                    productos[indice].update(cambios)
                    print("✅ Producto actualizado correctamente.")
                else:
                    print("⚠️ No se realizaron cambios.")
            else:
                print("⚠️ Número inválido.")
        else:
            print("⚠️ Debés ingresar un número válido.")

    # -------------------------------------------
    # OPCIÓN 6: SALIR
    # -------------------------------------------
    elif opcion == "6":
        print("\n👋 Saliendo del sistema... ¡Hasta luego!")
        break

    else:
        print("⚠️ Opción no válida. Intentá nuevamente.")