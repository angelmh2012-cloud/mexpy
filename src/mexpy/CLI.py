
from pathlib import Path
import argparse
from sys import argv

parser = argparse.ArgumentParser(prog="mexpy")
parser.add_argument("--archivo", required=True, help="Ruta al archivo .mexpy")
args = parser.parse_args(argv)
texto_argumento = args.archivo

ruta_origen = Path(texto_argumento).resolve()