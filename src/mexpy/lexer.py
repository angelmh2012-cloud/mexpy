import tokenize





# def clasify_and_map_NAME(
#         lexema:  str,
#         contexto: dict[str, object],
#         tablas:  dict[str, dict[str, object]]
# )->str:
#     #Bro que es esto: javascript o python
#     for 

def clasify_gnrl(tokens, KEYWORDS, BUILTINS):
    resultado = []
    for token in tokens:
        if token.type == tokenize.NAME:
           resultado.append(KEYWORDS.get(token.string, BUILTINS.get(token.string, token.string)))
        # elif token.type == tokenize.STRING:
        #     resultado.append(token)
        # elif token.type == tokenize.COMMENT:
        #     resultado.append(token)
        else:
            resultado.append(token)
            
    return resultado
        