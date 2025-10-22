#Ejercicio 02
'''
Simular el cálculo del precio final de un producto con iva aplicado,
como lo haria un módulo de negocio en un sistema de punto de venta o 
e-commerce.El proposito es entender cómo python infiere tipos de datos
automáticamente y cómo type hints ayudan a documentar la intención del código,
sin afectar la ejecución en tiempo real.
'''
def precio_final(precio_base: float, iva: float = 0.16) -> float:
    '''Función que calcula el precio final con IVA'''
    precio_con_iva = precio_base * (1 + iva)
    return (precio_con_iva) 
# Ejemplo
precio_base_producto = 100.0  # Precio del producto
precio_final_producto = precio_final(precio_base_producto)
print(f"El precio final del producto con IVA es: {precio_final_producto}")  