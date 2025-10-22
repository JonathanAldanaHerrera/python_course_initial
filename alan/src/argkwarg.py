# args
''' Recibe argumentos posicionales '''
def procesar_datos(*args) -> None:
	print(f"Args:  {args}")

# Keyword Arguments
''' Recibe argumentos key word '''
def procesar_datos_kw(**kwargs) -> None:
	print(f"Args:  {kwargs}")

 
procesar_datos(10, 5, 6, 3, 16)
procesar_datos_kw(name = 'alan', state = True)