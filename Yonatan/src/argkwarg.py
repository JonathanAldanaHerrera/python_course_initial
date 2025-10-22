
#Argumentos kwargs
def procesar_datos(*args) -> None:
    '''
        Recibe argumentos posicionales
    '''

    print(f"Argumentos {args}")

procesar_datos(1,2,3,4,5,6,7,7,8,9)

def procesar_datos_kw(**kwargs) -> None:
    '''
        Recibe argumentos de diccionario
    '''

    print(f"Argumentos {kwargs}")

procesar_datos_kw(nombre="ortiz", edad=25)