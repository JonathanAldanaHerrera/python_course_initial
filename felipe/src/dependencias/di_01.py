'''pattern Int
'''
from abc import ABC,abstractmethod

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
 
reporDB: IRepositorioDB = RepositorioDB()
repoApi: IRepositorioDB = ApiTercerosAdapter()

service= ServicePedido(repoApi)
service.crear_pedido("fast-food-set")


'''
Manual 
'''

class Conainter:
    def __init__(self):
        self.servicios={}

    def register(self, nombre, creator):
        self._servicios[nombre] = creator

    def resolver(self, nombre):
        return self._servicios[nombre]()
    
container = Conainter()
container.register("repositorio", lambda: RepositorioDB()) 
container.register("service", lambda: ServicePedido(container.resolver("repositorio")))
service = container.resolver("service")
#service