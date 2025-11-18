
productos = {}

while True:
    producto = input("Ingrese el nombre del producto (o 'fin' para salir): ").strip().title()
    if producto.lower() == "fin":
        break

    # Validar nombre no vacío
    if producto == "":
        print("⚠️ El nombre del producto no puede estar vacío.")
        continue

    # Validar precio numérico y positivo
    while True:
        precio = input(f"Ingrese el precio de {producto}: ").strip()
        try:
            precio = float(precio)
            if precio <= 0:
                print("⚠️ El precio debe ser un número positivo.")
                continue
            break
        except ValueError:
            print("⚠️ Ingrese un número válido para el precio.")

    # Evitar sobrescribir accidentalmente productos
    if producto in productos:
        print(f"🔁 El producto '{producto}' ya existe. Se actualizará el precio.")
    
    productos[producto] = precio

    print("\n📦 Diccionario actualizado:")
    for nombre, valor in productos.items():
        print(f"- {nombre}: ${valor:.2f}")
    print("-" * 40)

print("\n✅ Carga finalizada. Productos registrados:")
for nombre, valor in productos.items():
    print(f"- {nombre}: ${valor:.2f}")