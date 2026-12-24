
from pathlib import Path
import argparse
from sys import argv

parser = argparse.ArgumentParser(prog="mexpy")
parser.add_argument("--archivo", required=True, help="Ruta al archivo .mexpy")
args = parser.parse_args(argv)
texto_argumento = args.archivo

route_code = Path(texto_argumento).resolve()

# Qué hace: lee el contenido UTF-8 completo del archivo al que apunta ruta.
# Qué recibe: ruta (Path) vía argumento de open(), modo y codificación.
# Qué devuelve: str con el código fuente listo para transpiler.py.
with route_code.open("r", encoding="utf-8") as archivo_abierto:
    codigo_fuente = archivo_abierto.read()