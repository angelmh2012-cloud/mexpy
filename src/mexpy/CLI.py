from pathlib import Path
import argparse
import sys

from . import transpilador


def leer_fuente_utf8(route_code: Path) -> str:
    if not route_code.is_file():
        raise FileNotFoundError(f"No se encontró el archivo fuente: {route_code}")

    with route_code.open("r", encoding="utf-8") as archivo_abierto:
        return archivo_abierto.read()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mexpy")
    parser.add_argument("--archivo", required=True, help="Ruta al archivo .mexpy")
    args = parser.parse_args(argv)
    route_code = Path(args.archivo).resolve()

    try:
        codigo_fuente = leer_fuente_utf8(route_code)
        entorno = {"__name__": "__main__", "__file__": str(route_code)}
        objeto_codigo = transpilador.transpilar(codigo_fuente, str(route_code))
        exec(objeto_codigo, entorno)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"Error al leer '{route_code}': {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
