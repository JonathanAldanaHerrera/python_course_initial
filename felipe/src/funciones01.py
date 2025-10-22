
# funcion
def saludar_persona(nombre: str)-> str:
    ''' Funcion que devuelve un saludo'''
    return f"Hola {nombre}"

print(saludar_persona("Philip"))

# funcion con default
def saludo_generico(nombre = "usuario")-> str:
    return f"Hola {nombre}"

print(saludo_generico())

# funcion con kwargs


#lambda functions

def suma(num1: int,num2: int)->int:
    return num1 + num2
suma_lambda = lambda n1, n2 : n1 + n2
print(suma(2,3))
print(suma_lambda(2,3))

# Map y Filter

# Map
'''
 Map modifica o Itera cada elemento de la lista u objeto
'''
lista_numeros = [1, 2, 3, 4, 5]
set = {1,2,3,3}
print(set)
tipo_dato = type(map(lambda x: x**2, lista_numeros))

print(f"Tipo de dato {tipo_dato}")

cuadrados = list(map(lambda x: x**2, lista_numeros))

print(f"Tipo de dato {cuadrados}")

# filter
'''
 Filter selecciona cada  elemento de la lista u objeto
'''
pares = list(filter(lambda x: x%2 ==0, lista_numeros))

print(pares)