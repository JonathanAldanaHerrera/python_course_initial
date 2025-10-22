#args

# Argumentos posicionales
def procesar_datos(*args) -> None:
    """ Recibe argunmentos posicionales"""
    print(f"Argumentos: {args}")

#Keyboard arguments
def procesar_datos_kw(**kwargs) -> None:
    """ Recibe argunmentos posicionales"""
    print(f"Argumentos: {kwargs}")

procesar_datos(10, 50, 5, 4, 2)
procesar_datos_kw(nombre = "Jonathan", status=True)