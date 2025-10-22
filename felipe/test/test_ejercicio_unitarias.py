from src.ejercicio_unitarias import Cliente, DiscountProduct,HttpClient
from unittest.mock import Mock 

 

def test_validar_email_success():
    #arrange
    email_valido = "mail@valido.net"
    
    #Action
    client_tst = Cliente("cliente",email_valido)

    #assert

    assert client_tst.validar_email() is True


    
def test_calculate_discount():
    #arrange
    porcentaje = 10
    price = 100
    #Action
    discount_tst = DiscountProduct(price)

    #assert

    assert discount_tst.calculadescuentos(porcentaje) == 90

#def test_http_request_succes(mokeypath):
    # arrange
 #   id = 15
  #  http_mock = Mock(status_code = 200)
   # http_mock.jso
   