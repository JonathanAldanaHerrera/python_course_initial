from abc import ABC, abstractmethod
from dependency_injector import containers, providers
#interfaz define comportamiento
class IRepositorioDB(ABC):
    @abstractmethod
    def guardar(self, pedido:str):
        pass

#Implementacion de interfaz
class RepositorioDB(IRepositorioDB):
    def guardar(self, pedido):
        print(f"Pedido {pedido} almacenado exitosamente")
    
class ApiTercerosAdapter(IRepositorioDB):
    def guardar(self,pedido):
        print(f"Pedido guardado de forma distinta {pedido}")

#Logica de negocio
class ServicePedido:
    def __init__(self,repositorio: IRepositorioDB):
        self.repo = repositorio

    def crear_pedido(self,pedido:str):
        print("Notificacion por mensaje")
        print("Impresion de orden")
        self.repo.guardar(pedido)
        print("Notificacion de almacenado")

class Contenedor(containers.DeclarativeContainer):
    repositorio = providers.Singleton(RepositorioDB)
    service = providers.Factory(ServicePedido, repositorio=repositorio)

container = Contenedor()
service_instance = container.service()

service_instance.crear_pedido("Pan de muerto")