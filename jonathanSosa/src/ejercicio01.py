# UNA LINEA
"""
    MULTILINEA
"""
variable_numero = 3

print(type(variable_numero))

variable_numero = "hola"

print(type(variable_numero))

a, b, c = 1, 2, 3
print(a + b)

a = b = c = 2
print(a * a)

#compresiones
#lista de numeros
numeros =[1, 2, 3, 4, 5]

pares = [numero for numero in numeros if numero % 2 == 0]
print(type(pares))
print(pares)