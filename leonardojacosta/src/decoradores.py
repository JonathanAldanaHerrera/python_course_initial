import time

#Utilidad de time
print("Time",time.time())
sum([i**2 for i in range(100000)])
print("Time",time.time())



def decorador(func):
    def envoltura():
        print("Inicio")
        func()
        print("Final")
    return envoltura
'''Decorador que calcula el tiempo de ejecucion de una funcion'''

def decorador_tiempo_calc(func):
    def wrapper():
        inicio = time.time()
        func()
        fin = time.time()
        print(f"Tiempo de ejecucion {fin - inicio} segundos.")
    return wrapper

@decorador
@decorador_tiempo_calc
def saludo():
    # print("Inicio")
    print("Hola Mundo")
    # print("Final")

saludo()
# funcion_decorada = decorador(saludo)
# funcion_decorada()

