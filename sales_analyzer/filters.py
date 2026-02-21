from .exceptions import DataValidationError


def filtrar_por_fecha(rows, fecha_min, fecha_max):
    if fecha_min > fecha_max:
        raise DataValidationError("fecha_min no puede ser mayor que fecha_max")

    return [
        row for row in rows
        if fecha_min <= row["fecha"] <= fecha_max
    ]