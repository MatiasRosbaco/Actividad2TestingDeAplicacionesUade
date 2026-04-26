"""
main.py - Punto de entrada de la aplicación.
Permite ejecutar una demo del sistema de descuentos por consola.
"""
from app.descuentos import (
    calcular_descuento,
    aplicar_descuento_categoria,
    validar_cupon,
)


def demo() -> None:
    print("=" * 50)
    print("   Sistema de Descuentos - Demo")
    print("=" * 50)

    # Descuento porcentual directo
    precio = 1500.0
    porcentaje = 20
    final = calcular_descuento(precio, porcentaje)
    print(f"Precio ${precio} con {porcentaje}% off  ->  ${final}")

    # Descuento por categoría de cliente
    for categoria in ("regular", "premium", "vip"):
        final_cat = aplicar_descuento_categoria(precio, categoria)
        print(f"Categoría {categoria:<8} -> ${final_cat}")

    # Validación de cupón
    cupones = ["VERANO25", "abc12345", "123", "PROMO2026"]
    print("\nValidación de cupones:")
    for cupon in cupones:
        estado = "OK" if validar_cupon(cupon) else "INVÁLIDO"
        print(f"  {cupon:<12} -> {estado}")


if __name__ == "__main__":
    demo()
