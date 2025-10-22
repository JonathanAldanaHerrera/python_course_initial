
# calculo precio con iva
#funcion
def calculo_precioiva(precio: float, iva: float) -> int:
    '''precio con iva'''
    return precio + (precio * iva)

#lambda
'''
precio_iva  retornar el precio con iva
precio: float formato entero con decimales
iva: float con decimales (.10)

'''
precio_iva= (lambda precio, iva: precio +(precio * iva))

print(calculo_precioiva(100,.16))
print(precio_iva(100,.16))



