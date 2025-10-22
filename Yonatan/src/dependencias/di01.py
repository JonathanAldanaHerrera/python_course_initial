class RepositorioDB: 
    def guardar(self, pedido:str):
        print(f"Pedido {pedido} almacenado")

repo = RepositorioDB()

class ServicePedidos:
    '''Por Constructor'''
    def __init__(self, repositorio: RepositorioDB):
        self.repo = repositorio

    def crear_pedido(self, pedido:str):
        self.repo.guardar(pedido)

pedido = ServicePedidos(repo)

pedido.crear_pedido("mac")

# class ServicePedidosDos:
#     '''Por Metodo Set'''
#     def set_repo(self, repositorio: RepositorioDB):
#         self.repo = repositorio
    
#     def crear_pedido(self, pedido:str):
#         self.repo.guardar(pedido)

# pedido_2 = ServicePedidosDos()
# pedido_2.set_repo(repo)

# pedido_2.crear_pedido("mac 2")

# from abc import ABC, abstractmethod

# class IRepositorioDB(ABC):
#     @abstractmethod
#     def guardar(self, pedido:str):
#         pass    

# class RepositorioDBDos(IRepositorioDB):
#     def guardar(self, pedido):
#         print(f"Pedido {pedido} almacenado")

# class ServicePedidosTres:
#     '''Por interface-like patterns'''
#     def __init__(self, repositorio: IRepositorioDB):
#         self.repo = repositorio

#     def crear_pedido(self, pedido:str):
#         self.repo.guardar(pedido)

# repo_2: IRepositorioDB = RepositorioDBDos()
# pedido_3 = ServicePedidosTres(repo_2)
# pedido_3.crear_pedido('mac 3')

# class Container:
#     '''Por inyeccion manual '''
#     def __init__(self):
#         self._servicios = {}

#     def register(self, nombre, creator):
#         self._servicios[nombre] = creator

#     def resolve(self, nombre):
#         return self._servicios[nombre]()
    
# container = Container()
# container.register('repositorio', lambda: RepositorioDBDos())
# container.register('service', lambda: ServicePedidosTres(container.resolve("repositorio")))

# service = container.resolve("service")
# service.crear_pedido("mac 4")
