#!/usr/bin/env python3
"""Primera clase de Normateo. Los pedidos son ficticios."""
import argparse
import csv
import io
import re
from pathlib import Path

PEDIDOS_CSV_FICTICIOS = """id_pedido;fecha;cliente;importe_ars;estado_tienda
PED-501;2026-11-10;"Almacén; sucursal centro";18.500,00;entregado
PED-502;2026-11-10;Estudio Sur;42.000,50;entregado
PED-503;2026-11-11;Ferretería Mitre;S/D;entregado
PED-504;2026-11-12;Librería Norte;15.200,00;cancelado
PED-505;2026-11-12;Café Central;29.900,00;entregado
"""
IMPORTE_ARS = re.compile(r"(-?)\$?[ \t]*([0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)(?:,([0-9]{2}))?")
CAMPOS = {"id_pedido", "cliente", "importe_ars", "estado_tienda"}


def a_centavos(texto):
    dato = IMPORTE_ARS.fullmatch(texto.strip())
    if dato is None:
        raise ValueError("Importe fuera del formato ARS")
    signo, pesos, fraccion = dato.groups()
    centavos = 100 * int(pesos.replace(".", "")) + int(fraccion or "0")
    return -centavos if signo else centavos


def cargar_pedidos(archivo):
    lector = csv.DictReader(archivo, delimiter=";", strict=True)
    cabecera = lector.fieldnames or []
    if not CAMPOS.issubset(cabecera) or len(cabecera) != len(set(cabecera)):
        raise ValueError("Faltan encabezados requeridos o hay encabezados repetidos")
    vistos, validos, observados = {}, {}, []
    cancelados = 0
    for fila in lector:
        codigo = (fila["id_pedido"] or "").strip().upper()
        estado = (fila["estado_tienda"] or "").strip().lower()
        linea = lector.line_num
        if estado == "cancelado":
            cancelados += 1
            continue
        try:
            if not codigo or estado != "entregado":
                raise ValueError("Falta el código o el estado es desconocido")
            if codigo in vistos:
                validos.pop(codigo, None)
                raise ValueError(f"Pedido duplicado. Primera aparición en línea {vistos[codigo]}")
            vistos[codigo] = linea
            centavos = a_centavos(fila["importe_ars"] or "")
            if centavos <= 0:
                raise ValueError("El importe de un pedido entregado debe ser positivo")
            validos[codigo] = {"centavos": centavos, "cliente": fila["cliente"] or ""}
        except ValueError as error:
            observados.append((linea, codigo, str(error)))
    return validos, observados, cancelados


def main():
    parser = argparse.ArgumentParser(description="Leé y controlá un CSV ficticio de pedidos.")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--crear-caso", action="store_true", help="Guardá una copia del CSV de práctica.")
    action.add_argument("--archivo", type=Path, help="Leé un CSV de práctica desde disco.")
    args = parser.parse_args()
    try:
        if args.crear_caso:
            ruta = Path("pedidos-noviembre.csv")
            with ruta.open("x", encoding="utf-8-sig", newline="") as destino:
                destino.write(PEDIDOS_CSV_FICTICIOS)
            print(f"Archivo creado: {ruta}. Probá ahora --archivo {ruta}.")
            return
        if args.archivo:
            with args.archivo.open(encoding="utf-8-sig", newline="") as archivo:
                validos, observados, cancelados = cargar_pedidos(archivo)
        else:
            validos, observados, cancelados = cargar_pedidos(io.StringIO(PEDIDOS_CSV_FICTICIOS, newline=""))
    except (OSError, csv.Error, ValueError) as error:
        parser.exit(2, f"Revisá la entrada: {error}\n")
    print(f"Pedidos válidos: {len(validos)} | Observaciones: {len(observados)} | Cancelados: {cancelados}")
    print("Códigos válidos:", ", ".join(sorted(validos)))
    for linea, codigo, motivo in observados:
        print(f"Línea {linea}, {codigo or '(sin código)'}: {motivo}")


if __name__ == "__main__":
    main()
