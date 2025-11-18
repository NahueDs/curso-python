# ========================================
# 🧩 Sistema de Gestión de Productos (Versión mejorada)
# Autor: Nahuel G. De Salvo
# Fecha: 2025-11-06
# Talento Tech - Iniciación con Python
# ========================================

from colorama import Fore, Style, init
from datetime import datetime

# Inicializar colorama
init(autoreset=True)

productos = []

def mostrar_menu():
    print(Fore.CYAN + "\n📦 SISTEMA DE GESTIÓN DE PRODUCTOS")
    print(Fore.YELLOW + "1. Agregar producto")
    print(Fore.BLUE + "2. Mostrar productos")
    print(Fore.GREEN + "3. Buscar producto")
    print(Fore.LIGHTMAGENTA_EX + "4. Editar producto")
    print(Fore.WHITE + "5. Eliminar producto")
    print(Fore.RED + "6. Salir" + Style.RESET_ALL)

def agregar_producto():
    print(Fore.GREEN + "\n🟢 AGREGAR PRODUCTO\n")
    nombre = input("Nombre del producto: ").strip()
    if not nombre:
        print(Fore.RED + "❌ El nombre no puede estar vacío.")
        return

    categoria = input("Categoría: ").strip()
    if not categoria:
        print(Fore.RED + "❌ La categoría no puede estar vacía.")
        return

    while True:
        try:
            precio = float(input("Precio: $"))
            break
        except ValueError:
            print(Fore.RED + "⚠️ Ingresá un valor numérico válido.")

    fecha_compra = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    producto = {
        "nombre": nombre,
        "categoria": categoria,
        "precio": precio,
        "fecha": fecha_compra
    }
    productos.append(producto)
    print(Fore.GREEN + f"✅ Producto '{nombre}' agregado correctamente.")

def mostrar_productos():
    print(Fore.CYAN + "\n📋 LISTA DE PRODUCTOS:\n")
    if not productos:
        print(Fore.RED + "No hay productos cargados.")
        return
    for i, p in enumerate(productos, 1):
        print(f"{i}. {Fore.YELLOW}{p['nombre']} - {p['categoria']} - ${p['precio']} ({p['fecha']})")

def buscar_producto():
    termino = input(Fore.CYAN + "\n🔍 Ingresá el nombre o categoría a buscar: ").lower()
    encontrados = [p for p in productos if termino in p['nombre'].lower() or termino in p['categoria'].lower()]
    if encontrados:
        print(Fore.GREEN + f"\n✅ {len(encontrados)} producto(s) encontrado(s):\n")
        for p in encontrados:
            print(f"- {p['nombre']} ({p['categoria']}) - ${p['precio']} - {p['fecha']}")
    else:
        print(Fore.RED + "❌ No se encontraron productos con ese término.")

def editar_producto():
    mostrar_productos()
    if not productos:
        return
    try:
        indice = int(input("\nNúmero del producto a editar: ")) - 1
        if indice < 0 or indice >= len(productos):
            print(Fore.RED + "❌ Número inválido.")
            return

        p = productos[indice]
        print(Fore.CYAN + f"✏️ Editando '{p['nombre']}' (Enter para mantener el valor actual)")

        nuevo_nombre = input(f"Nuevo nombre ({p['nombre']}): ").strip()
        nueva_categoria = input(f"Nueva categoría ({p['categoria']}): ").strip()
        nuevo_precio = input(f"Nuevo precio (${p['precio']}): ").strip()

        if nuevo_nombre:
            p["nombre"] = nuevo_nombre
        if nueva_categoria:
            p["categoria"] = nueva_categoria
        if nuevo_precio:
            try:
                p["precio"] = float(nuevo_precio)
            except ValueError:
                print(Fore.RED + "⚠️ Precio no válido, se mantiene el anterior.")

        print(Fore.GREEN + "✅ Producto actualizado correctamente.")
    except ValueError:
        print(Fore.RED + "⚠️ Ingresá un número válido.")

def eliminar_producto():
    mostrar_productos()
    if not productos:
        return
    try:
        indice = int(input("\nNúmero del producto a eliminar: ")) - 1
        if 0 <= indice < len(productos):
            eliminado = productos.pop(indice)
            print(Fore.RED + f"🗑️ Producto '{eliminado['nombre']}' eliminado correctamente.")
        else:
            print(Fore.RED + "❌ Número inválido.")
    except ValueError:
        print(Fore.RED + "⚠️ Ingresá un número válido.")

# --- Bucle principal ---
while True:
    mostrar_menu()
    opcion = input(Fore.CYAN + "\nSeleccioná una opción: ").strip()

    if opcion == "1":
        agregar_producto()
    elif opcion == "2":
        mostrar_productos()
    elif opcion == "3":
        buscar_producto()
    elif opcion == "4":
        editar_producto()
    elif opcion == "5":
        eliminar_producto()
    elif opcion == "6":
        print(Fore.MAGENTA + "\n👋 Gracias por usar el sistema. ¡Hasta pronto!\n")
        break
    else:
        print(Fore.RED + "⚠️ Opción inválida, intentá nuevamente.")