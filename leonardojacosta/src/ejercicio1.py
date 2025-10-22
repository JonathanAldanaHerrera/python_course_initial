#SerieFibonacci con generadores

def fibonacci(limit:int):
    '''Genera la serie Fibo hasta limit'''
    print("Inicio del generador Fibonacci")

    a,b=0,1
    for i in range(limit):
        print(f"Posicion {i}: {a}")
        yield a
        a,b= b, a+b
    
    print("Fin del generador Fibonacci")

for numero in fibonacci(6):
    print(f"En generador Fibonacci {numero}")
