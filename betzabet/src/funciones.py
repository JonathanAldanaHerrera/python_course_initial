#Funciones 
def saludar(nombre: str) -> str:
    ''' Función que devuelve un saludo '''
    return f"Hola {nombre}"
print(saludar("Betzabet"))


def saludo_generico(nombre = "Usuario") -> str:
    ''' Función que devuelve un saludo genérico '''
    return f"Hola {nombre}"
print(saludo_generico())  # Llama a la función con argumento por defecto "Usuario"
print(saludo_generico("Betzabet"))  # Llama a la función con un argumento

# Función con argumento kwargs

#Funcion lambda
def sumar(a: int, b: int) -> int:
    ''' Función que devuelve la suma de dos números '''
    return a + b

suma_lambda = lambda c, d: c + d
print(sumar(3, 5))  # Imprime la suma de 3 y 5 usando la función sumar
print(suma_lambda(4, 5))  # Imprime la suma de 4 y 5 usando la función lambda

#Funcion map y filter
# set se utiliza para no duplicar valores
''' 
Un map aplica una función a todos los elementos de un iterable (como una lista) y devuelve un nuevo iterable con los resultados.
Un filter filtra los elementos de un iterable basándose en una función que devuelve True o False. Devuelve un nuevo iterable con los 
elementos que cumplen la condición.
'''
numeros = [1, 2, 3, 4, 5]
#map
cuadrados = list(map(lambda x: x**2, numeros))
tipo_de_dato = type(cuadrados)
print(tipo_de_dato)  # Imprime el tipo de dato de la variable cuadrados
print(cuadrados)  # Imprime la lista de cuadrados de los números

#filter
numeros_pares = list(filter(lambda x: x % 2 == 0, numeros))
print(numeros_pares)  # Imprime la lista de números pares

