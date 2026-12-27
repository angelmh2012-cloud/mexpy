import io
import tokenize
from types import CodeType

from . import diccionario, lexer


def transpilar(codigo_fuente: str, filename: str = "<string>") -> CodeType:
    lector = io.StringIO(codigo_fuente)
    tokens = tokenize.generate_tokens(lector.readline)
    tokens_traducidos = lexer.clasify_gnrl(
        tokens, diccionario.KEYWORDS, diccionario.BUILTINS
    )
    codigo_python = tokenize.untokenize(tokens_traducidos)
    return compile(codigo_python, filename, "exec")
