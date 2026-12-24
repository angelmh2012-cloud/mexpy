import diccionario
import tokenize
import lexer
import io
import CLI

lector = io.StringIO(CLI.archivo)

tokens = tokenize.generate_tokens(lector.readline)

ReadyTokens = lexer.clasify_gnrl(tokens, diccionario.KEYWORDS, diccionario.BUILTINS)
code_mexpy = (tokenize.untokenize(ReadyTokens)) #Convierte los tokens traducidos a codigo ejecutable
#Que luego debe convertirse en un objeto para ser ejecutado con exec()
object_code = compile(code_mexpy, CLI.route_code, "exec")