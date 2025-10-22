def fibonacci(n: int):
    """
    Generador que produce la secuencia de Fibonacci hasta n números.
    
    Args:
        n: El numero limite para generar la secuencia

    Returns:
        El producto de la secuencia
    """

    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1

fib_list = list(fibonacci(8))
print(f"Secuencia de Fibonacci hasta {8} números:")
print(fib_list)
