# analisadores/lexico.py

TABELA_PALAVRAS = {
    'public': 'public', 'class': 'class', 'static': 'static', 'void': 'void',
    'main': 'main', 'String': 'String', 'double': 'double', 'if': 'if',
    'else': 'else', 'while': 'while', 'System.out.println': 'System.out.println',
    'lerDouble': 'lerDouble',
    '==': 'OP_REL', '!=': 'OP_REL', '>=': 'OP_REL', '<=': 'OP_REL', '>': 'OP_REL', '<': 'OP_REL',
    '=': 'ASSIGN', '+': 'OP_AD', '-': 'OP_AD', '*': 'OP_MUL', '/': 'OP_MUL',
    '(': 'LPAREN', ')': 'RPAREN', '{': 'LBRACE', '}': 'RBRACE',
    '[': 'LBRACK', ']': 'RBRACK', ',': 'COMMA', ';': 'SEMICOLON'
}

def Token(tipo, valor):
    return {"tipo": tipo, "valor": valor}

def lexer(codigo_texto):
    codigo = codigo_texto
    
    # Isola o comando de impressão completo
    codigo = codigo.replace("System.out.println", " System.out.println ")
    
    # Isola operadores de dois caracteres
    for op in ['==', '!=', '>=', '<=']:
        codigo = codigo.replace(op, f" {op} ")
        
    # Isola caracteres e pontuações únicas
    simbolos = ['=', '+', '-', '*', '/', '(', ')', '{', '}', '[', ']', ',', ';', '>', '<']
    for s in simbolos:
        codigo = codigo.replace(s, f" {s} ")
    
    # Reconstrói os operadores compostos que foram indevidamente espaçados
    codigo = codigo.replace(">  =", ">=").replace("<  =", "<=").replace("=  =", "==").replace("!  =", "!=")
    
    palavras = codigo.split()
    lista_tokens = []
    
    for pal in palavras:
        if pal in TABELA_PALAVRAS:
            lista_tokens.append(Token(TABELA_PALAVRAS[pal], pal))
        elif pal.replace('.', '', 1).isdigit():
            lista_tokens.append(Token('NUM', pal))
        elif pal.isidentifier():
            lista_tokens.append(Token('ID', pal))
            
    lista_tokens.append(Token('EOF', '$'))
    return lista_tokens