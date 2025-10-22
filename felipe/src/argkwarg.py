# args

#argumentos poscionales
def procesar_datos(*args) -> None:
    ''' Recibe argumentos posicionales '''
    print(f"Argumentos: {args}")

#argumentos clave valor

def procesar_datos_kw(**kwargs) -> None:
    ''' Recibe argumentos clave valor '''
    print(f"Argumentos kwargs: {kwargs}")

procesar_datos(10,50,5,4,2)
procesar_datos_kw(nombre="Pipe", state = True)