"""
test_descuentos.py
Tests automatizados con pytest para el sistema de descuentos.

Cubre los tres tipos de casos requeridos por la consigna:
  - Caso exitoso (happy path)
  - Caso de error (manejo de excepciones)
  - Caso borde (edge case)
"""
import pytest
from app.descuentos import (
    calcular_descuento,
    aplicar_descuento_categoria,
    validar_cupon,
)


# ------------------------------------------------------------------
# 1) CASOS EXITOSOS  (happy path)
# ------------------------------------------------------------------
class TestCasosExitosos:
    """Tests donde la función debe devolver un resultado correcto."""

    def test_descuento_20_porciento_sobre_100(self):
        """Aplicar 20% de descuento a $100 debe devolver $80."""
        assert calcular_descuento(100, 20) == 80.0

    def test_descuento_decimal_redondeado(self):
        """Aplicar 10% a $150.50 debe devolver $135.45 (con 2 decimales)."""
        assert calcular_descuento(150.50, 10) == 135.45

    def test_categoria_vip_aplica_25_porciento(self):
        """Cliente VIP recibe 25% de descuento sobre el precio original."""
        assert aplicar_descuento_categoria(200, "vip") == 150.0

    def test_cupon_valido_formato_correcto(self):
        """Cupón con 8 caracteres alfanuméricos en mayúscula es válido."""
        assert validar_cupon("VERANO25") is True


# ------------------------------------------------------------------
# 2) CASOS DE ERROR  (deben lanzar excepciones)
# ------------------------------------------------------------------
class TestCasosDeError:
    """Tests donde la función debe lanzar una excepción esperada."""

    def test_porcentaje_negativo_lanza_value_error(self):
        """Un porcentaje negativo no es válido -> ValueError."""
        with pytest.raises(ValueError, match="entre 0 y 100"):
            calcular_descuento(100, -5)

    def test_porcentaje_mayor_a_100_lanza_value_error(self):
        """Un porcentaje > 100 no es válido -> ValueError."""
        with pytest.raises(ValueError, match="entre 0 y 100"):
            calcular_descuento(100, 150)

    def test_precio_negativo_lanza_value_error(self):
        """Un precio negativo no es válido -> ValueError."""
        with pytest.raises(ValueError, match="no puede ser negativo"):
            calcular_descuento(-50, 10)

    def test_categoria_inexistente_lanza_value_error(self):
        """Una categoría desconocida no es válida -> ValueError."""
        with pytest.raises(ValueError, match="Categoría inválida"):
            aplicar_descuento_categoria(100, "diamond")

    def test_precio_no_numerico_lanza_type_error(self):
        """Un precio que no es numérico -> TypeError."""
        with pytest.raises(TypeError):
            calcular_descuento("100", 10)


# ------------------------------------------------------------------
# 3) CASOS BORDE  (edge cases)
# ------------------------------------------------------------------
class TestCasosBorde:
    """Tests sobre los límites del dominio: 0, 100, vacío, etc."""

    def test_borde_descuento_de_cero_porciento(self):
        """0% de descuento debe devolver el mismo precio."""
        assert calcular_descuento(100, 0) == 100.0

    def test_borde_descuento_de_cien_porciento(self):
        """100% de descuento debe devolver $0."""
        assert calcular_descuento(100, 100) == 0.0

    def test_borde_precio_cero(self):
        """Precio = 0 con cualquier descuento debe devolver $0."""
        assert calcular_descuento(0, 50) == 0.0

    def test_borde_cupon_largo_incorrecto(self):
        """Cupón con menos de 8 caracteres es inválido."""
        assert validar_cupon("ABC") is False

    def test_borde_cupon_minusculas(self):
        """Cupón con minúsculas no cumple el formato y es inválido."""
        assert validar_cupon("verano25") is False

    def test_borde_cupon_vacio(self):
        """Cupón vacío es inválido."""
        assert validar_cupon("") is False

    def test_borde_cupon_con_simbolos(self):
        """Cupón con símbolos especiales es inválido (no alfanumérico)."""
        assert validar_cupon("VERANO@5") is False


# ------------------------------------------------------------------
# 4) PARAMETRIZADO  (varios casos en un solo test)
# ------------------------------------------------------------------
@pytest.mark.parametrize(
    "precio,porcentaje,esperado",
    [
        (100, 50, 50.0),
        (200, 25, 150.0),
        (1000, 10, 900.0),
        (99.99, 0, 99.99),
        (50, 100, 0.0),
    ],
)
def test_descuentos_parametrizados(precio, porcentaje, esperado):
    """Batería de combinaciones precio/porcentaje válidas."""
    assert calcular_descuento(precio, porcentaje) == esperado
