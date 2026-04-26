"""
Módulo: descuentos.py
Descripción: Lógica del sistema de descuentos para una tienda online.
Autor: Mati
"""

# Tabla de descuentos por categoría de cliente (en porcentaje)
DESCUENTOS_CATEGORIA = {
    "regular": 0,
    "premium": 10,
    "vip": 25,
}

# Largo válido de un cupón
LARGO_CUPON = 8


def calcular_descuento(precio: float, porcentaje: float) -> float:
    """
    Calcula el precio final luego de aplicar un descuento porcentual.

    Args:
        precio: Precio original del producto (>= 0).
        porcentaje: Porcentaje de descuento a aplicar (0 a 100).

    Returns:
        Precio final con dos decimales.

    Raises:
        TypeError: Si los parámetros no son numéricos.
        ValueError: Si el precio es negativo o el porcentaje está fuera de [0, 100].
    """
    if not isinstance(precio, (int, float)) or isinstance(precio, bool):
        raise TypeError("El precio debe ser numérico (int o float).")
    if not isinstance(porcentaje, (int, float)) or isinstance(porcentaje, bool):
        raise TypeError("El porcentaje debe ser numérico (int o float).")

    if precio < 0:
        raise ValueError("El precio no puede ser negativo.")
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100.")

    descuento = precio * (porcentaje / 100)
    return round(precio - descuento, 2)


def aplicar_descuento_categoria(precio: float, categoria: str) -> float:
    """
    Aplica un descuento según la categoría de cliente.

    Args:
        precio: Precio original.
        categoria: Una de "regular", "premium" o "vip".

    Returns:
        Precio final luego del descuento de categoría.

    Raises:
        ValueError: Si la categoría no es válida.
    """
    if categoria not in DESCUENTOS_CATEGORIA:
        categorias_validas = ", ".join(DESCUENTOS_CATEGORIA.keys())
        raise ValueError(
            f"Categoría inválida: '{categoria}'. Debe ser una de: {categorias_validas}."
        )
    return calcular_descuento(precio, DESCUENTOS_CATEGORIA[categoria])


def validar_cupon(codigo: str) -> bool:
    """
    Valida si un código de cupón cumple con el formato requerido.
    Reglas: longitud exacta de 8 caracteres, solo letras mayúsculas y números.

    Args:
        codigo: Código del cupón a validar.

    Returns:
        True si el cupón es válido, False en caso contrario.
    """
    if not isinstance(codigo, str):
        return False
    if len(codigo) != LARGO_CUPON:
        return False
    return codigo.isalnum() and codigo.upper() == codigo
