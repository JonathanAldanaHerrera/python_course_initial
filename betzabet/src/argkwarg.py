#args
def procesar_datos(*args)-> None:
    ''' Recibe argumentos posicionales '''
    print(f"Argumentos: {args}")

#keywords args
def procesar_datos_kw(**kwargs) -> None:
    ''' Recibe argumentos con palabras clave '''
    print(f"{kwargs}")
procesar_datos(10,50,5,4,20)  # Llama a la función con varios argumentos posicionales
procesar_datos_kw(nombre="Betzabet", status = True)  # Llama a la función con varios argumentos con palabras clave
