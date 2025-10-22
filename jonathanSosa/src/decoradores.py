import time

"""
print("Time", time.time())
sum([i**2 for i in range(100000)])
print("Time", time.time())
"""

def decorador(func):
    def envoltura():
        print("Inicio")
        func()
        print("Fin")
    return envoltura

#decorador que calcule el timepo de ejecucion de una funcion
def decorador_tiempo(func):
    def wrapper():
        inicio = time.time()
        func()
        fin - time.time()
        print(f"tiempo de ejecucion: {fin - inicio} segundos.")
    return wrapper

@decorador       
def saludo():
    #print("inicio")
    print("hola mundo")
    #print("fin")

saludo()

#funcion_decorada = decorador(saludo)
#funcion_decorada()

