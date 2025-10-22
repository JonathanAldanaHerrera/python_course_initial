import time
def decorador(func):
    def envoltura():
        print("Inicio")
        func()
        print("Final")
    return envoltura




'''Decorador que nos calcule el tiempo de ejecución de una función'''

def decorador_tiempo(func):
    def envoltura(*args, **kwargs):
        inicio = time.time()
        func(*args, **kwargs)
        fin = time.time()
        print(f"Tiempo de ejecución: {fin - inicio} segundos")
    return envoltura

@decorador_tiempo
def funcion_lenta(segundos):
    '''Función que simula una tarea lenta'''
    time.sleep(segundos)
    print(f"Función lenta terminó después de {segundos} segundos") 
funcion_lenta(2) 

@decorador
def saludo():
    print("Hola mundo")
saludo()