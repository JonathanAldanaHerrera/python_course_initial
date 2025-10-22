variable = 3
print (type(variable))

variable = ''
print (type(variable))

a, b, c = 1, 2, 3
print(a + b)

a = b = c = 2
print(a * 2)

# Compresiones
# Lista de nums
numeros = [1 ,2, 3, 4, 5, 6, 7, 8]
pares = [numero for numero in numeros if numero % 2 == 0]

print(pares)