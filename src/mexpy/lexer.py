import tokenize

def clasify_gnrl(tokens, KEYWORDS, BUILTINS):
    resultado = []
    for token in tokens:
        if token.type == tokenize.NAME:
            traduccion = KEYWORDS.get(
                token.string, BUILTINS.get(token.string, token.string)
            )
            resultado.append(token._replace(string=traduccion))
        # elif token.type == tokenize.STRING:
        #     resultado.append(token)
        # elif token.type == tokenize.COMMENT:
        #     resultado.append(token)
        else:
            resultado.append(token)
            
    return resultado
        