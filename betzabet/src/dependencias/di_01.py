'''class RepositorioBD:
    def guardar(self, pedido):      
        print(f"Pedido {pedido} almacenado exitosamente")
    
class ServicioPedidos:
    def set_repo(self, repositorio: RepositorioBD) -> None:
        #Inyeccion de dependencia 
        self.repositorio = repositorio  
    
    def crear_pedido(self, pedido: str) -> None:
        print("Notificación por mensaje")
        print("Impresión de orden")
        self.repositorio.guardar(pedido)
        print("Notificación de almacenado")
        
#Inyeccion de dependencias para el constructor
repo = RepositorioBD()
servicio = ServicioPedidos()
#Llamada del setter de inyección de dependencia
servicio.set_repo(repo) 
#Uso del servicio con la dependencia inyectada
servicio.crear_pedido("Pedido001")'''

'''
interfaces como patrones
'''
from abc import ABC, abstractmethod

class IRepositorio(ABC):
    @abstractmethod
    def guardar(self, pedido):      
        pass
class RepositorioBD(IRepositorio):
    def guardar(self, pedido):      
        print(f"Pedido {pedido} almacenado correctamente")
        
class ServicioPedidos:
    def __init__(self, repositorio: IRepositorio) -> None:
        #Inyección de dependencia via constructor 
        self.repositorio = repositorio  
    
    def crear_pedido(self, pedido: str) -> None:
        print("Notificación por mensaje")
        print("Impresión de orden")
        self.repositorio.guardar(pedido)
        print("Notificación de almacenado")

#Inyeccion de dependencias para el constructor
#repoDB: IRepositorio = RepositorioBD()
#servicio = ServicioPedidos(repoDB)

#servicio.crear_pedido("Pedido002")

'''Inyeccion manual de dependencias'''

class Container:
    def __init__(self) -> None:
        self.servicios = {}
        
    def registrar(self, nombre: str, creator) -> None:
        self.servicios[nombre] = creator
            
    def resolver(self, nombre: str):
        return self.servicios[nombre]()
        
container = Container()
container.registrar("repositorio", lambda: RepositorioBD())
container.registrar("servicio", lambda: ServicioPedidos(container.resolver("repositorio")))

servicio = container.resolver("servicio")
servicio.crear_pedido("Pedido003")  
