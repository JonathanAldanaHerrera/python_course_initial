import pytest
from unittest.mock import MagicMock
from src.dependencias.di01 import ServicePedidos, RepositorioDB 

def test_crear_pedido_llama_a_guardar():
    # Arrange
    repo_mock = MagicMock(spec=RepositorioDB)
    service = ServicePedidos(repo_mock)
    pedido = "Pedido123"

    # Act
    service.crear_pedido(pedido)

    # Assert
    repo_mock.guardar.assert_called_once_with(pedido)
