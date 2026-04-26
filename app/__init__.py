"""Paquete app - lógica de negocio del sistema de descuentos."""
from app.descuentos import (
    calcular_descuento,
    aplicar_descuento_categoria,
    validar_cupon,
)

__all__ = ["calcular_descuento", "aplicar_descuento_categoria", "validar_cupon"]
