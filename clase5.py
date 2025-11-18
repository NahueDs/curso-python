# Registro de ingresos durante 6 meses con nombres de meses

meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"]
ingresos = []  

i = 0
while i < len(meses):
    ingreso = float(input(f"Ingresá el ingreso de {meses[i]}: "))

    # Validar que sea positivo
    if ingreso < 0:
        print("❌ El valor no es válido. Ingresá un número positivo.")
        continue  # vuelve a pedir el mismo mes

    ingresos.append(ingreso)  
    i += 1

# Calcular total y promedio
total = sum(ingresos)
promedio = total / len(ingresos)

# Mostrar resultados
print("\n📊 Resultados:")
for mes, valor in zip(meses, ingresos):
    print(f"{mes}: ${valor:.2f}")

print(f"\nTotal acumulado en 6 meses: ${total:.2f}")
print(f"Promedio mensual: ${promedio:.2f}")