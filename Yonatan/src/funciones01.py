def saludar(nombre: str) -> str:
    ''' Funcion que devuelve un saludo '''
    return f"Hola {nombre}"

print(saludar('Yonas'))

#Saludo con argumento obsional
def saludo_generico(nombre: str = "Usuario") -> str:
    return f"Hola {nombre}"


print(saludo_generico())

#Lamdas 
def suma(n1: int, n2: int) -> int:
    '''Suma de dos numero'''
    return n1+n2

suma_lambda = lambda n1,n2 : n1+n2

print(suma(1,2))
print(suma_lambda(1,2))

#Map
lista_numeros = [1,2,3,4,5]

cuadrados = list(map(lambda x: x**2, lista_numeros))

print(cuadrados)

#Filter
pares = list(filter(lambda x: x%2==0, lista_numeros))

print(pares)