iva = 16 / 100

''' Calcula el precio con Iva de un producto '''
def mostrar_precio_final(precio: float) -> float:
  return round((precio * iva) + precio, 2)

print('Ingresa el precio del producto: ')
precio: float = float(input())

print(f'Precio Sin Iva: ${precio}\n El precio con Iva del producto es de: ${round(mostrar_precio_final(precio), 2)}')