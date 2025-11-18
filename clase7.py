# Programa: Registro de nombres de clientes - TalentoLab

clientes = []  # Lista para guardar los nombres

print("🟢 Carga de nombres de clientes (escribí 'fin' para terminar)\n")

while True:
    nombre = input("Ingresá el nombre del cliente: ").strip()
    
    # Si el usuario escribe 'fin', se termina la carga
    if nombre.lower() == "fin":
        break
    
    # Validación: no puede estar vacío
    if nombre == "":
        print("⚠️ El nombre no puede estar vacío. Intentá nuevamente.")
        continue

    # Pasamos el nombre a minúsculas para que se ordene correctamente
    clientes.append(nombre.lower())

# Ordenamos alfabéticamente
clientes.sort()

# Mostramos la lista ordenada
print("\n✅ Lista de clientes ordenada alfabéticamente:")
for i, cliente in enumerate(clientes, start=1):
    print(f"{i}. {cliente.capitalize()}")  # Capitalizamos al mostrar

print(f"\nTotal de clientes cargados: {len(clientes)}")