from abc import ABC, abstractmethod
from dependency_injector import containers, providers

class IRepositorioDB(ABC):
  @abstractmethod
  def guardar(self, pedido):
    pass

class RepositorioDB(IRepositorioDB):
  def guardar(self, pedido):
    print(f"Pedido {pedido} almacenado exitosamente")

class ApiTercerosAdapter(IRepositorioDB):
  def guardar(self, pedido):
    print(f"Pedido {pedido} se manda a api")
  
class ServicePedido:
  def __init__(self, repositorio: IRepositorioDB):
    self.repo = repositorio
  
  def crear_pedido(self, pedido: str):
    print("Notificación po mensaje DI")
    print("Impresión de orden DI")
    self.repo.guardar(pedido)
    print("Notificación de almacenado DI")

# Dependency injector pip package
class Contenedor(containers.DeclarativeContainer):
  repositorio = providers.Singleton(RepositorioDB)
  service = providers.Factory(ServicePedido, repositorio = repositorio)
  

container = Contenedor()
service_instance = container.service()

service_instance.crear_pedido("Pam")