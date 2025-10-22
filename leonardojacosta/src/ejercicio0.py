#Comentario en una linea
"""
Comentarios Multilineas
"""

variable_numero = 3
variable_bool= True
print(type(variable_numero))

variable_numero= 'Hola'
print(type(variable_numero))

a,b,c =1,2,3
print(a+b+c)

a=b=c=2
print(a*b)

#Compresiones
#Lista de numeros
numeros=[1,2,3,4,5,6]

pares = [numero for numero in numeros if numero%2==0]
print(type(pares))
print(pares)