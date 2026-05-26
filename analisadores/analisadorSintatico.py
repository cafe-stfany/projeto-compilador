# analisadores/sintatico.py
from . import analisadorSemantico

tokens = []
posicao = 0
codigo_objeto = []

def token_atual():
    return tokens[posicao]

def casar(tipo_esperado):
    global posicao
    if token_atual()['tipo'] == tipo_esperado:
        posicao += 1
    else:
        print(f"Erro Sintático: Esperava {tipo_esperado} mas veio '{token_atual()['valor']}'")
        posicao += 1 # Avança para não travar em loop

def compilar(lista_de_tokens):
    global tokens, posicao, codigo_objeto
    tokens = lista_de_tokens
    posicao = 0
    codigo_objeto = []
    analisadorSemantico.reset_tabela()
    
    regra_PROG()
    return codigo_objeto

def regra_PROG():
    codigo_objeto.append("INPP")
    casar('public'); casar('class'); casar('ID'); casar('LBRACE')
    casar('public'); casar('static'); casar('void'); casar('main')
    casar('LPAREN'); casar('String'); casar('LBRACK'); casar('RBRACK'); casar('ID'); casar('RPAREN')
    casar('LBRACE')
    
    regra_CMDS()
    
    casar('RBRACE'); casar('RBRACE')
    codigo_objeto.append("PARA")

def regra_CMDS():
    tipo = token_atual()['tipo']
    if tipo == 'double':
        regra_DC()
    elif tipo in ['if', 'while']:
        regra_CMD_COND()
        regra_CMDS()
    elif tipo in ['System.out.println', 'ID']:
        regra_CMD()
        regra_MAIS_CMDS()

def regra_DC():
    casar('double')
    regra_VARS()
    regra_MAIS_CMDS()

def regra_VARS():
    nome_var = token_atual()['valor']
    casar('ID')
    analisadorSemantico.declarar_variavel(nome_var)
    codigo_objeto.append("ALME 1")
    regra_MAIS_VAR()

def regra_MAIS_VAR():
    if token_atual()['tipo'] == 'COMMA':
        casar('COMMA')
        regra_VARS()

def regra_MAIS_CMDS():
    if token_atual()['tipo'] == 'SEMICOLON':
        casar('SEMICOLON')
        regra_CMDS()

def regra_CMD():
    tipo = token_atual()['tipo']
    if tipo == 'System.out.println':
        casar('System.out.println'); casar('LPAREN')
        regra_EXPRESSAO()
        casar('RPAREN')
        codigo_objeto.append("IMPR")
    elif tipo == 'ID':
        nome_var = token_atual()['valor']
        casar('ID')
        casar('ASSIGN')
        regra_EXP_IDENT(nome_var)

def regra_EXP_IDENT(nome_var):
    # EXP_IDENT -> lerDouble() | EXPRESSAO
    if token_atual()['tipo'] == 'lerDouble':
        casar('lerDouble')
        casar('LPAREN')   # Consome o (
        casar('RPAREN')   # Consome o )
        codigo_objeto.append("LEIT")
        end = analisadorSemantico.obter_endereco(nome_var)
        codigo_objeto.append(f"ARMZ {end}")
    else:
        regra_EXPRESSAO()
        end = analisadorSemantico.obter_endereco(nome_var)
        codigo_objeto.append(f"ARMZ {end}")

def regra_CMD_COND():
    tipo = token_atual()['tipo']
    if tipo == 'if':
        casar('if'); casar('LPAREN')
        regra_CONDICAO()
        casar('RPAREN'); casar('LBRACE')
        
        pos_dsvf = len(codigo_objeto)
        codigo_objeto.append("DSVF _PENDENTE_")
        
        regra_CMDS()
        casar('RBRACE')
        
        pos_dsvi = len(codigo_objeto)
        codigo_objeto.append("DSVI _PENDENTE_")
        
        codigo_objeto[pos_dsvf] = f"DSVF {len(codigo_objeto)}"
        
        regra_PFALSA()
        codigo_objeto[pos_dsvi] = f"DSVI {len(codigo_objeto)}"
        
    elif tipo == 'while':
        inicio_loop = len(codigo_objeto)
        casar('while'); casar('LPAREN')
        regra_CONDICAO()
        casar('RPAREN'); casar('LBRACE')
        
        pos_dsvf = len(codigo_objeto)
        codigo_objeto.append("DSVF _PENDENTE_")
        
        regra_CMDS()
        casar('RBRACE')
        
        codigo_objeto.append(f"DSVI {inicio_loop}")
        codigo_objeto[pos_dsvf] = f"DSVF {len(codigo_objeto)}"

def regra_PFALSA():
    if token_atual()['tipo'] == 'else':
        casar('else'); casar('LBRACE')
        regra_CMDS()
        casar('RBRACE')

def regra_CONDICAO():
    regra_EXPRESSAO()
    operador = token_atual()['valor']
    casar('OP_REL')
    regra_EXPRESSAO()
    
    if operador == '>': codigo_objeto.append("CPMA")
    elif operador == '<': codigo_objeto.append("CPME")
    elif operador == '==': codigo_objeto.append("CPEG")

def regra_EXPRESSAO():
    regra_TERMO()
    regra_OUTROS_TERMOS()

def regra_OUTROS_TERMOS():
    if token_atual()['tipo'] == 'OP_AD':
        op = token_atual()['valor']
        casar('OP_AD')
        regra_TERMO()
        if op == '+': codigo_objeto.append("ADIC")
        elif op == '-': codigo_objeto.append("SUBT")
        regra_OUTROS_TERMOS()

def regra_TERMO():
    regra_FATOR()
    regra_MAIS_FATORES()

def regra_FATOR():
    tipo = token_atual()['tipo']
    valor = token_atual()['valor']
    if tipo == 'ID':
        casar('ID')
        end = analisadorSemantico.obter_endereco(valor)
        codigo_objeto.append(f"CRVL {end}")
    elif tipo == 'NUM':
        casar('NUM')
        codigo_objeto.append(f"CRCT {valor}")
    elif tipo == 'LPAREN':
        casar('LPAREN')
        regra_EXPRESSAO()
        casar('RPAREN')

def regra_MAIS_FATORES():
    if token_atual()['tipo'] == 'OP_MUL':
        op = token_atual()['valor']
        casar('OP_MUL')
        regra_FATOR()
        if op == '*': codigo_objeto.append("MULT")
        elif op == '/': codigo_objeto.append("DIVI")
        regra_MAIS_FATORES()