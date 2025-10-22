
def fibonacci_generator(n) -> int:
    '''Generador de la secuencia de Fibonacci'''
    a, b = 0, 1
    for i in range(n):
        yield a  # Funciona como un append en una lista?
        a, b = b, a + b # a = b; b = a + b
#usando el generador
print("con el generador")

for numero in fibonacci_generator(10):
    print(numero, end=" ")   
print()  # Salto de línea 
        