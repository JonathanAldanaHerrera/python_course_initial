def funcion_fibonacci():
    """Generador que produce la secuencia infinita de números de Fibonacci."""
    a, b = 0, 1
    while True:
        # 'yield' convierte esta función en un generador
        yield a
        # Actualiza los valores para el siguiente número de Fibonacci
        a, b = b, a + b

# Instancia del generador
gen = funcion_fibonacci()

# Iterar sobre el generador para obtener los valores
for _ in range(10):
    "ejecuta el generador hasta el siguiente yield"
    print(next(gen))
