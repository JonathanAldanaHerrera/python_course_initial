# from dependencias.di_01 import RepositorioBD, ServicePedidos

# def test_validar_di_constructor():
#     #Arrange
#     pedido_valido="Hamburguesita"
#     #Llamada
#     pedido_test = RepositorioBD("Hamburguesita")
#     #Assert
#     assert pedido_test.validar_di_constructor() is True

import pytest
from unittest.mock import MagicMock
from dependencias.di_01 import ServicePedidos,RepositorioBD

def test_validar_di_constructor():
    #Arrange
    repo_mock= MagicMock(spec=RepositorioBD)
    service = ServicePedidos(repo_mock)
    pedido_valido="Hamburguesita"
    #Llamada
    service.crear_pedido(pedido_valido)
    #Assert
    repo_mock.guardar.assert_called_once_with(pedido_valido)