import csv
from .exceptions import DataValidationError


def read_csv(path):
    try:
        with open(path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)
    except FileNotFoundError:
        raise DataValidationError(f"Archivo no encontrado: {path}")