from abc import ABC, abstractmethod
# class RepositorioBD:
#   def guardar(self, pedido: str):
#     print(f"Pedido {pedido} almacenado exitosamente")
    
# class ServicePedidos:
#   def __init__(self, repositorio: RepositorioBD):
#     self.repositorio = repositorio
  
#   def crear_pedido(self, pedido: str):
#     print("Notificación po mensaje")
#     print("Impresión de orden")
#     self.repositorio.guardar(pedido)
#     print("Notificación de almacenado")

# # Inyección por construcción
# repo = RepositorioBD()
# service = ServicePedidos(repo)
# service.crear_pedido("pizza")

'''
  Interfaces como patrones
'''  

class IRepositorioDB(ABC):
  @abstractmethod
  def guardar(self, pedido):
    pass

class RepositorioDB(IRepositorioDB):
  def guardar(self, pedido):
    print(f"Pedido {pedido} almacenado exitosamente")
  
class ApiTercerosAdapter(IRepositorioDB):
    def guardar(self, pedido):
        print(f"Guardado pero de forma distinta: {pedido}")
  
class ServicePedido:
  def __init__(self, repositorio: IRepositorioDB):
    self.repo = repositorio
  
  def crear_pedido(self, pedido: str):
    print("Notificación po mensaje DI")
    print("Impresión de orden DI")
    self.repo.guardar(pedido)
    print("Notificación de almacenado DI")

repoDB: IRepositorioDB = RepositorioDB()

service = ServicePedido(repoDB)

service.crear_pedido("Pizza")

'''
  Inyección manual de dependencias
'''
# class Container:
#     def __init__(self):
#         self._servicios = {}
        
#     def register(self, nombre, creator):
#         self._servicios[nombre] = creator
        
#     def resolver(self, nombre):
#         return self._servicios[nombre]()
    
# container = Container()
# container.register("repositorio", lambda: ApiTercerosAdapter())
# container.register("service", lambda: ServicePedido(container.resolver("repositorio")))


# service = container.resolver("service")

# service.crear_pedido("Taquitos")