from .exceptions import BusinessLogicError


def ventas_por_producto(rows):
    totals = {}

    for row in rows:
        producto = row["producto"]
        importe = row["cantidad"] * row["precio"]

        totals[producto] = totals.get(producto, 0.0) + importe

    return totals