#Comentarios en un alinea 
"""
Para comentarios multilinea usamos 
triple comillas
"""
"""
comentrio 
multilinea
"""

variable_numero = 3
print(variable_numero)  # Imprime el valor de la variable_numero    
varable_boolean = True
print(varable_boolean)  # Imprime el valor de la varable_boolean

#Asignacion multiple
a, b, c = 1, 2, 3
print(a)  # Imprime el valor de a
print(b)  # Imprime el valor de b
print(c)  # Imprime el valor de c
print(a, b, c)  # Imprime los valores de a, b y c en una sola linea
print(a+b+c)  # Imprime la suma de a, b y c
#compresiones 
lista_numeros = [1, 2, 3, 4, 5]
pares = [num for num in lista_numeros if num % 2 == 0 ]
print(pares)  # Imprime la lista de numeros pares
print(type(pares))  # Imprime el tipo de dato de la variable pares
