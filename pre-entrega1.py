# ========================================
# 🧩 Sistema de Gestión Básica de Productos
# Autor: Nahuel G. De Salvo
# Fecha: 2025-10-23
# Talento Tech - Iniciación con Python
# ========================================

productos = []  # Lista global para almacenar los productos como diccionarios

# -------------------------------------------
# FUNCIONES PRINCIPALES
# -------------------------------------------

def agregar_producto():
    """Agrega un nuevo producto validando nombre, categoría y precio."""
    print("\n➕ Agregar Producto")

    nombre = input("Nombre del producto: ").strip().lower()
    while not nombre:
        print("⚠️ El nombre no puede estar vacío.")
        nombre = input("Nombre del producto: ").strip().lower()

    categoria = input("Categoría del producto: ").strip().lower()
    while not categoria:
        print("⚠️ La categoría no puede estar vacía.")
        categoria = input("Categoría del producto: ").strip().lower()

    while True:
        precio = input("Precio (sin centavos): ").strip()
        if precio.isdigit():
            precio = int(precio)
            break
        print("⚠️ Ingresá solo números enteros.")

    productos.append({"nombre": nombre, "categoria": categoria, "precio": precio})
    print(f"✅ Producto '{nombre.capitalize()}' agregado correctamente.")


def mostrar_productos():
    """Muestra los productos agrupados por categoría."""
    if not productos:
        print("\n⚠️ No hay productos registrados.")
        return

    categorias = sorted(set(p["categoria"] for p in productos))
    print("\n📂 Categorías disponibles:")
    for i, cat in enumerate(categorias, start=1):
        print(f"{i}. {cat.capitalize()}")

    opcion = input("Seleccioná una categoría por número: ").strip()
    if not opcion.isdigit() or int(opcion) not in range(1, len(categorias) + 1):
        print("⚠️ Opción inválida.")
        return

    categoria_elegida = categorias[int(opcion) - 1]
    print(f"\n🗂️ Productos en la categoría: {categoria_elegida.capitalize()}")
    encontrados = [p for p in productos if p["categoria"] == categoria_elegida]

    if encontrados:
        for i, p in enumerate(encontrados, start=1):
            print(f"{i}. {p['nombre'].capitalize()} - ${p['precio']}")
    else:
        print("❌ No hay productos en esta categoría.")


def buscar_producto():
    """Busca un producto por nombre dentro de una categoría."""
    if not productos:
        print("\n⚠️ No hay productos registrados.")
        return

    categorias = sorted(set(p["categoria"] for p in productos))
    print("\n📂 Categorías disponibles:")
    for i, cat in enumerate(categorias, start=1):
        print(f"{i}. {cat.capitalize()}")

    opcion = input("Seleccioná una categoría por número: ").strip()
    if not opcion.isdigit() or int(opcion) not in range(1, len(categorias) + 1):
        print("⚠️ Opción inválida.")
        return

    categoria_elegida = categorias[int(opcion) - 1]
    nombre_buscar = input("Ingresá parte del nombre: ").strip().lower()

    encontrados = [
        p for p in productos
        if p["categoria"] == categoria_elegida and nombre_buscar in p["nombre"]
    ]

    if encontrados:
        for p in encontrados:
            print(f"✅ {p['nombre'].capitalize()} | "
                  f"Categoría: {p['categoria'].capitalize()} | "
                  f"Precio: ${p['precio']}")
    else:
        print("❌ No se encontraron coincidencias.")


def eliminar_producto():
    """Elimina un producto de la lista según su número."""
    if not productos:
        print("\n⚠️ No hay productos para eliminar.")
        return

    print("\n🗑️ Lista de productos:")
    for i, p in enumerate(productos, start=1):
        print(f"{i}. {p['nombre'].capitalize()} - "
              f"{p['categoria'].capitalize()} (${p['precio']})")

    opcion = input("Ingresá el número a eliminar: ").strip()
    if opcion.isdigit():
        indice = int(opcion) - 1
        if 0 <= indice < len(productos):
            eliminado = productos.pop(indice)
            print(f"✅ Producto '{eliminado['nombre'].capitalize()}' eliminado.")
        else:
            print("⚠️ Número inválido.")
    else:
        print("⚠️ Debés ingresar un número válido.")


def editar_producto():
    """Permite modificar precio o categoría de un producto existente."""
    if not productos:
        print("\n⚠️ No hay productos para editar.")
        return

    print("\n✏️ Lista de productos:")
    for i, p in enumerate(productos, start=1):
        print(f"{i}. {p['nombre'].capitalize()} - ${p['precio']} ({p['categoria']})")

    opcion = input("Ingresá el número a editar: ").strip()
    if not opcion.isdigit() or not (1 <= int(opcion) <= len(productos)):
        print("⚠️ Opción inválida.")
        return

    indice = int(opcion) - 1
    nuevo_precio = input("Nuevo precio (enter para mantener): ").strip()
    nueva_categoria = input("Nueva categoría (enter para mantener): ").strip().lower()

    if nuevo_precio.isdigit():
        productos[indice]["precio"] = int(nuevo_precio)
    if nueva_categoria:
        productos[indice]["categoria"] = nueva_categoria

    print("✅ Producto actualizado correctamente.")


def menu_principal():
    """Muestra el menú principal y ejecuta la opción seleccionada."""
    while True:
        print("\n📦 Sistema de Gestión Básica de Productos")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Buscar producto")
        print("4. Eliminar producto")
        print("5. Editar producto")
        print("6. Salir")

        opcion = input("Seleccioná una opción: ").strip()

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            buscar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            editar_producto()
        elif opcion == "6":
            print("\n👋 Saliendo del sistema... ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción no válida. Intentá nuevamente.")


# -------------------------------------------
# EJECUCIÓN DEL PROGRAMA
# -------------------------------------------
if __name__ == "__main__":
    menu_principal()