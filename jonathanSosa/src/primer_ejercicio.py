# Función para calcular el precio final con IVA
def calcular_precio_final(precio_base: float, iva: float) -> float:
    """
    Calcula el precio final de un producto, sumando el IVA al precio base.
    """
    return precio_base * (1 + iva / 100)

# Ejemplo de uso
precio_base = 100.0  # Precio base del producto
iva = 16.0  # IVA en porcentaje

precio_final = calcular_precio_final(precio_base, iva)

print(f"El precio final con IVA es: {precio_final}")
