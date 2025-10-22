from abc import ABC, abstractmethod
from dependency_injector import containers, providers

# interface define comportamiento
class IRepositorioDB(ABC):
    @abstractmethod
    def guardar(self, pedido):
        pass

# implementacion de interface
class RepositorioDB(IRepositorioDB):
    def guardar(self, pedido: str):
        print(f"Pedido {pedido} almacenado con exito")

class ApiTercerosAdapter(IRepositorioDB):
    def guardar(self, pedido: str):
        print(f"guardado pero de forma distinta {pedido}")

# logica de negocio
class ServicePedido:
    def __init__(self, repositorio: IRepositorioDB):
        self.repositorio =  repositorio
    
    def crear_pedido(self, pedido: str):
        print("notificacion por mensaje")
        print("impresion de orden")
        self.repositorio.guardar(pedido)
        print("notificacion de almacenado")

# dependency injector with pip package
class Contenedor(containers.DeclarativeContainer):
    repositorio = providers.Singleton(RepositorioDB)
    service = providers.Factory(ServicePedido, repositorio = repositorio)

container = Contenedor()
service_instance = container.service()
service_instance_two = container.service()

service_instance.crear_pedido("Sopes")
service_instance_two.crear_pedido("Sopes")

print(service_instance_two is service_instance)