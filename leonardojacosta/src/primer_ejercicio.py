'''Simular el calculo de un producto con IVA aplicado
 Se debe entender como py infiere tipos
 aplicar typehints que ayuden a documentar el codigo'''

def calcular_precio(costo: float)->float:
    '''Funcion que devuelve el precio de un producto'''
    iva= 0.16
    print("Hola")
    return f"El precio del producto con IVA aplicado es {costo+costo*iva}"

print(calcular_precio(100))
