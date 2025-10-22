# comentarios linea sencilla
"""
multilinea double quote
"""
'''
Tipos de Datos Python 
'''
## convention snake_case
variable_numero = 3
variable_numero = True
print(type(variable_numero))

variable_numero = "Hola"

print(type(variable_numero))

a, b, c = 1, 2, 3

print(a + b)

a = b = c =2

print(a * a)

# compresion 
# lista
numeros = [1, 2, 3, 4, 5]
pares = [numero for numero in numeros if numero % 2 == 0]
print(type(pares))
print(pares)