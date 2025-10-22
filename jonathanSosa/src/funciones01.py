def saludar(nombre: str) -> str:
    """funcion que devuelve un saludo"""
    return f"Hola{nombre}"
    
print(saludar("Jonathan"))

def saludo_generico(nombre = "Usuario"):
    return f"Hola {nombre}"

print(saludo_generico("Jonas"))

#funcion con argumento kwargs

#lambda
def suma(num1: int, num2: int) -> int:
    """suma de numeros"""
    return num1 + num2

suma_lambda = lambda n1, n2: n1 + n2


print(suma(2, 3))
print (suma_lambda(2, 3))

#map y filter
lista_numeros = [1,2,3,4,5]
print("antes de map y de filter")
print(lista_numeros)

cuadrados = list(map(lambda x: x**2, lista_numeros))

print(cuadrados)


tipo_dato = type(map(lambda x: x**2, lista_numeros))
print("tipo de dato {tipo_dato}")

#filter
pares = list(filter(lambda x: x%2 ==0, lista_numeros))
print("despues de map y de filter")
print(pares)