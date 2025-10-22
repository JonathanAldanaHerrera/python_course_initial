import unittest
from src.dependencias.di_02 import ServicePedido,RepositorioDB, ApiTercerosAdapter,IRepositorioDB
from unittest.mock import Mock

class PruebaDI(unittest.TestCase):
    
        def test_validate_crear_pedido_DB(self):
            mock_repositorio = Mock(spec=IRepositorioDB)
            servicio = ServicePedido(mock_repositorio)
            pedido="Gollete"
            servicio.crear_pedido(pedido)
            mock_repositorio.guardar.assert_called_once_with(pedido) 

        def test_service_pedido_con_api_terceros(self):
            # Arrange
            mock_repositorio_api = Mock(spec=IRepositorioDB)  
            servicio = ServicePedido(mock_repositorio_api)
            pedido = "Pan Muerto"        
            # Act
            servicio.crear_pedido(pedido)
        
            # Assert
            mock_repositorio_api.guardar.assert_called_once_with(pedido)
# PEnd como alcanzar la inyeccion sencilla

      