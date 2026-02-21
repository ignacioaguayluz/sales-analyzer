from datetime import datetime
from sales_analyzer.io import read_csv
from sales_analyzer.normalization import normalize_data
from sales_analyzer.filters import filtrar_por_fecha
from sales_analyzer.business import ventas_por_producto
from sales_analyzer.exceptions import DataValidationError


def main():
    try:
        raw = read_csv("ventas_ejemplo.csv")
        data = normalize_data(raw)

        fecha_min = datetime(2024, 1, 1)
        fecha_max = datetime(2024, 12, 31)

        data_filtrada = filtrar_por_fecha(data, fecha_min, fecha_max)
        resultado = ventas_por_producto(data_filtrada)

        for producto, total in resultado.items():
            print(f"{producto}: {total:.2f}")

    except DataValidationError as e:
        print("Error de validación:", e)


if __name__ == "__main__":
    main()