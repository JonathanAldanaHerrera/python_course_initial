
import unittest
from src.dependencias.di02 import ServicePedido, IRepositorioDB
from unittest.mock import Mock

class TestServicePedido(unittest.TestCase):
    """
    Pruebas unitarias para la lógica de negocio de ServicePedido.
    """

    def setUp(self):
        """
        Configura el entorno antes de cada prueba.
        Creamos un objeto Mock que simula ser el IRepositorioDB.
        """
        # Mock para simular la dependencia (el repositorio)
        # spec=IRepositorioDB para asegurar que el Mock tiene el método 'guardar'
        self.mock_repositorio = Mock(spec=IRepositorioDB)
        
        #  instancia del ServicePedido, inyectando el Mock
        self.service_pedido = ServicePedido(repositorio=self.mock_repositorio)

    def test_crear_pedido(self):
        # Arranqge
        pedido_a_probar = "Enchiladas Suizas"

        #llamada
        self.service_pedido.crear_pedido(pedido_a_probar)
        
        # assert
        
        #  método 'guardar' del repositorio fue llamado
        self.mock_repositorio.guardar.assert_called_once()
        
        # método 'guardar' fue llamado con el pedido correcto
        self.mock_repositorio.guardar.assert_called_with(pedido_a_probar)

# Para ejecutar las pruebas directamente
if __name__ == '__main__':
    # argv para evitar errores de unittest al ejecutar desde la consola
    unittest.main(argv=['first-arg-is-ignored'], exit=False)

