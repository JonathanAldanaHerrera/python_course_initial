from abc import ABC, abstractmethod
from dependency_injector import containers, providers

#Interfaz
class IRepositorioDB(ABC):
    @abstractmethod
    def guardar(self, pedido:str):
        pass    

#Implementacion de interfaz
class RepositorioDB(IRepositorioDB):
    def guardar(self, pedido):
        print(f"Pedido {pedido} almacenado")

#Logica de negocio
class ServicePedidos:
    '''Por interface-like patterns'''
    def __init__(self, repositorio: IRepositorioDB):
        self.repo = repositorio

    def crear_pedido(self, pedido:str):
        self.repo.guardar(pedido)

# Dependency Injector
class Contenedor(containers.DeclarativeContainer):
    repositorio = providers.Singleton(RepositorioDB)
    service = providers.Factory(ServicePedidos, repositorio = repositorio)

container = Contenedor()

service_instance = container.service()
service_instance_2 = container.service()

service_instance.crear_pedido("mac 1")
service_instance_2.crear_pedido("mac 1")

print(service_instance_2 is service_instance)