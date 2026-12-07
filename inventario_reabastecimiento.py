"""
Autor: Daniel Alberto Goez Noreña
"""

# ---------------------------------------------------------------
# DATOS INICIALES (matriz de inventario)
# Formato de cada fila:
# [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
# ---------------------------------------------------------------

inventario = [
    ["A001", "Cuaderno", 25, 30],
    ["A002", "Lápiz", 80, 50],
    ["A003", "Borrador", 10, 20],
    ["A004", "Resaltador", 15, 15],
    ["A005", "Regla", 3, 12],
    ["A006", "Marcador", 40, 60]
]


# ---------------------------------------------------------------
# MÓDULO (función): calcula la cantidad exacta a pedir
# ---------------------------------------------------------------

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve cuántas unidades se deben pedir."""

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# ---------------------------------------------------------------
# MÓDULO (procedimiento): recorre la matriz y muestra el informe
# ---------------------------------------------------------------

def mostrar_informe(matriz):

    print("=" * 45)
    print("   INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 45)
    print(f"{'Artículo':<20}{'Cantidad a pedir':>20}")
    print("-" * 45)

    total_a_pedir = 0
    articulos_a_reabastecer = 0

    # Recorre cada fila de la matriz
    for fila in matriz:

        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_a_pedir(
            stock_actual, stock_minimo
        )

        print(f"{nombre:<20}{cantidad:>20}")

        total_a_pedir = total_a_pedir + cantidad

        if cantidad > 0:
            articulos_a_reabastecer = articulos_a_reabastecer + 1

    print("-" * 45)
    print(f"Artículos que se deben reabastecer: {articulos_a_reabastecer}")
    print(f"Total de unidades a pedir: {total_a_pedir}")
    print("=" * 45)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

mostrar_informe(inventario)