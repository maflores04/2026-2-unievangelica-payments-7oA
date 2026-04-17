import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

def test_calcular_desconto_basico():

    # Arrange
    valor = 100
    taxa = 10

    # Act
    resultado = calcular_desconto(valor, taxa)

    # Assert
    assert resultado == 90


def test_calcular_desconto_zero():

    # Arrange
    valor = 100
    taxa = 0

    # Act
    resultado = calcular_desconto(valor, taxa)

    # Assert
    assert resultado == 100


def test_aplicar_juros_atraso_corrigido():

    # Arrange
    valor = 100
    dias = 5
    taxa = 0.01

    # Act
    resultado = aplicar_juros_atraso(valor, dias)

    # Assert
    esperado = valor * (1 + taxa * dias)
    assert resultado == pytest.approx(esperado)


def test_aplicar_juros_sem_atraso():

    # Arrange
    valor = 200
    dias = 0
    taxa = 0.01

    # Act
    resultado = aplicar_juros_atraso(valor, dias)

    # Assert
    esperado = valor * (1 + taxa * dias)
    assert resultado == pytest.approx(esperado)


def test_reembolso_valor_exato():

    # Arrange
    valor_pago = 200
    valor_reembolso = 200

    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)

    # Assert
    assert resultado == 0


def test_reembolso_ultrapassa_limite():

    # Arrange
    valor_pago = 200
    valor_reembolso = 201

    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)

    # Assert
    assert resultado < 0  

def test_reembolso_parcial():

    # Arrange
    valor_pago = 200
    valor_reembolso = 50

    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)

    # Assert
    assert resultado == 150


def test_metodo_pagamento_pix():

    # Arrange
    metodo = "pix"

    # Act
    resultado = validar_metodo_pagamento(metodo)

    # Assert
    assert resultado is True


def test_metodo_pagamento_cartao_credito():

    # Arrange
    metodo = "cartao_credito"

    # Act
    resultado = validar_metodo_pagamento(metodo)

    # Assert
    assert resultado is True


def test_metodo_pagamento_cartao_debito():

    # Arrange
    metodo = "cartao_debito"

    # Act
    resultado = validar_metodo_pagamento(metodo)

    # Assert
    assert resultado is True


def test_metodo_pagamento_boleto():

    # Arrange
    metodo = "boleto"

    # Act
    resultado = validar_metodo_pagamento(metodo)

    # Assert
    assert resultado is True


def test_metodo_pagamento_invalido():

    # Arrange
    metodo = "bitcoin"

    # Act
    resultado = validar_metodo_pagamento(metodo)

    # Assert
    assert resultado is False


def test_metodo_pagamento_vazio():

    # Arrange
    metodo = ""

    # Act
    resultado = validar_metodo_pagamento(metodo)

    # Assert
    assert resultado is False


def test_metodo_pagamento_case_insensitive():

    # Arrange
    metodo = "PIX"

    # Act
    resultado = validar_metodo_pagamento(metodo)

    # Assert
    assert resultado is True