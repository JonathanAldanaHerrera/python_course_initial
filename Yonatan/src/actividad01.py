def calcular_precio_final(precio: float, tasa: float = 0.16) -> float:
    """
    Calcula el precio final de un producto incluyendo el IVA.

    Args:
        precio: el costro del producto antes de aplicar el iva.
        tasa: el porcentaje de IVA a aplicar (por defecto es 0.16)

    Returns:
        El precio del producto
    """

    precio_final = precio + (precio * tasa)


    return round(precio_final, 2)

#Caso 1: Precio base y tasa por defecto
producto_1 = 150
total_1 = calcular_precio_final(producto_1)

#Caso 2: Precio base y tasa del 20%
producto_2 = 45.99
tasa_iva_2 = 0.21
total_2 = calcular_precio_final(producto_2, tasa_iva_2)

print("-- RESULTADOS --")
print(f"Producto 1\n Precio: {producto_1} - total: {total_1}")
print(f"Producto 2\n Precio: {producto_2} - total: {total_2}")