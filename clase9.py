# ========================================
# 🧩 Sistema básico de gestión de productos
# Autor: Nahuel G. De Salvo
# Clase 9 - Funciones y Menús
# ========================================

productos = [] # Lista para almacenar los productos

def agregar_producto(): # Función para agregar un producto
    nombre = input("Ingrese el nombre del producto: ").strip()
    precio = input("Ingrese el precio: ").strip()
    if nombre and precio:
        productos.append({"nombre": nombre, "precio": precio})
        print(f"✅ Producto '{nombre}' agregado con éxito.\n")
    else:
        print("⚠️ Debe completar ambos campos.\n")

def consultar_productos(): # Función para consultar productos
    if not productos:
        print("⚠️ No hay productos cargados.\n")
    else:
        print("\n📦 Lista de productos:")
        for p in productos:
            print(f"- {p['nombre']}: ${p['precio']}")
        print()

def eliminar_producto(): # Función para eliminar un producto
    nombre = input("Ingrese el nombre del producto a eliminar: ").strip()
    for p in productos:
        if p["nombre"].lower() == nombre.lower():
            productos.remove(p)
            print(f"🗑️ Producto '{nombre}' eliminado.\n")
            return
    print("❌ Producto no encontrado.\n")

def menu(): # Función para mostrar el menú y manejar opciones
    while True:
        print("=== MENÚ DE PRODUCTOS ===")
        print("1. Agregar producto")
        print("2. Consultar productos")
        print("3. Eliminar producto")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            consultar_productos()
        elif opcion == "3":
            eliminar_producto()
        elif opcion == "4":
            print("👋 Saliendo del programa...")
            break
        else:
            print("⚠️ Opción no válida.\n")

menu()