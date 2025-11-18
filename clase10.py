# ========================================
# 🧩 Sistema de Gestión de Productos con Persistencia
# Autor: Nahuel G. De Salvo
# Fecha: 2025-10-30
# Talento Tech - Python Inicial | Clase 10
# ========================================

import json
import os

ARCHIVO = "productos.json"
productos = []

def cargar_productos():
    """
    Carga los productos desde un archivo JSON si existe.
    Si no hay archivo, inicia con una lista vacía.
    """
    global productos
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            try:
                productos = json.load(archivo)
            except json.JSONDecodeError:
                productos = []
    else:
        productos = []

def guardar_productos():
    """
    Guarda la lista de productos en un archivo JSON.
    """
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(productos, archivo, ensure_ascii=False, indent=4)

def agregar_producto():
    """
    Permite agregar un producto con validación.
    Se guarda automáticamente tras la carga.
    """
    while True:
        nombre = input("\nIngrese el nombre del producto (o 'volver' para cancelar): ").strip()
        if nombre.lower() == "volver":
            return "↩️ Operación cancelada."
        if not nombre:
            print("⚠️ El nombre no puede estar vacío.")
            continue

        while True:
            precio_str = input("Ingrese el precio del producto: ").strip()
            if precio_str.lower() == "volver":
                return "↩️ Operación cancelada."
            try:
                precio = float(precio_str)
                break
            except ValueError:
                print("⚠️ El precio debe ser un número válido. Escriba 'volver' para salir.")

        productos.append({"nombre": nombre, "precio": precio})
        guardar_productos()
        return f"✅ Producto '{nombre}' agregado y guardado correctamente."

def mostrar_productos():
    """
    Muestra todos los productos almacenados con su precio.
    """
    if not productos:
        return "📭 No hay productos cargados."
    
    lista = "\n📋 Lista de productos:\n"
    for i, prod in enumerate(productos, start=1):
        lista += f"{i}. {prod['nombre']} - ${prod['precio']:.2f}\n"
    lista += f"Total de productos: {len(productos)}"
    return lista

def eliminar_producto():
    """
    Elimina un producto por su nombre, con validación.
    Guarda automáticamente tras eliminar.
    """
    while True:
        nombre = input("\nIngrese el nombre del producto a eliminar (o 'volver' para cancelar): ").strip()
        if nombre.lower() == "volver":
            return "↩️ Operación cancelada."

        for prod in productos:
            if prod["nombre"].lower() == nombre.lower():
                productos.remove(prod)
                guardar_productos()
                return f"🗑️ Producto '{nombre}' eliminado correctamente."
        
        print(f"⚠️ No se encontró el producto '{nombre}'. Intente nuevamente o escriba 'volver'.")

def mostrar_menu():
    """
    Muestra el menú principal y gestiona las acciones del usuario.
    """
    while True:
        print("\n=== 📦 Menú de Gestión de Productos ===")
        print("1️⃣  Agregar producto")
        print("2️⃣  Mostrar productos")
        print("3️⃣  Eliminar producto")
        print("4️⃣  Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print(agregar_producto())
        elif opcion == "2":
            print(mostrar_productos())
        elif opcion == "3":
            print(eliminar_producto())
        elif opcion == "4":
            print("👋 Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción inválida. Intente nuevamente.")

# === Inicio del programa ===
cargar_productos()
mostrar_menu()