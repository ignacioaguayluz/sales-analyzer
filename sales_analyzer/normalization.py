from datetime import datetime
from .exceptions import DataValidationError


def normalize_data(rows):
    normalized = []

    for row in rows:
        try:
            normalized.append({
                "producto": row["producto"],
                "cantidad": float(row["cantidad"]),
                "precio": float(row.get("precio") or row.get("precio_unitario")),
                "fecha": datetime.strptime(row["fecha"], "%Y-%m-%d"),
            })
        except (ValueError, KeyError) as e:
            raise DataValidationError(f"Fila inválida: {row}. Error: {e}")

    return normalized