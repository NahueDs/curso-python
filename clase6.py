# Lista de nombres (ejemplo con problemas)
nombres = ["  Juan", "mARIA", "", "  ", "peDro", "ANA", "  lUis  ", "sofia gomez"]

# Contadores
contador_validos = 0
contador_invalidos = 0

print("✅ Lista de nombres procesados:")

for i, nombre in enumerate(nombres, start=1):
    # Limpiar espacios
    limpio = nombre.strip()
    
    # Validar vacío → se cuenta como inválido
    if limpio == "":
        print(f"{i}. ⚠️ Nombre vacío")
        contador_invalidos += 1
        continue
    
    # Formatear nombre con capitalize()
    valido = limpio.capitalize()
    
    # Mostrar nombre corregido numerado
    print(f"{i}. {valido}")
    contador_validos += 1

# Resultados finales
total = contador_validos + contador_invalidos
porc_validos = (contador_validos / total) * 100
porc_invalidos = (contador_invalidos / total) * 100

print("\n📊 Resultados del procesamiento:")
print(f"✔️ Nombres válidos encontrados: {contador_validos} ({porc_validos:.1f}%)")
print(f"❌ Nombres inválidos encontrados: {contador_invalidos} ({porc_invalidos:.1f}%)")
print(f"📦 Total de registros procesados: {total}")