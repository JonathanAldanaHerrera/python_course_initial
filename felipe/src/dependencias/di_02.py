from abc import ABC, abstractmethod
from dependency_injector import containers, providers

class IRepositorioDB(ABC):
    @abstractmethod
    def guardar(self, pedido):
        pass
class RepositorioDB(IRepositorioDB):
    def guardar(self, pedido):
        print(f"Pedido {pedido} almacenado con exito")

class ApiTercerosAdapter(IRepositorioDB):
    def guardar(self, pedido):
        print(f"Pedido {pedido} almacenado con exito por api terceros")

class ServicePedido:
    def __init__(self, repositorio: IRepositorioDB):
        self.repo = repositorio

    def crear_pedido(self, pedido: str):
        print("step 1")
        self.repo.guardar(pedido)
        print("step 2")
        print("step 3")

class Contenedor(containers.DeclarativeContainer):
    repositorio = providers.Singleton(RepositorioDB)
    service = providers.Factory(ServicePedido, repositorio=repositorio)

container = Contenedor()
service_instance = container.service()
service_instance_dos = container.service()

service_instance.crear_pedido("Gollete")
service_instance_dos.crear_pedido("Gollete")

print(service_instance is service_instance_dos)