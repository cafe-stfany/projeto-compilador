# Tabela de símbolos simplificada usando dicionário
tabela_simbolos = {}
contador_memoria = 0

def reset_tabela():
    global tabela_simbolos, contador_memoria
    tabela_simbolos = {}
    contador_memoria = 0

def declarar_variavel(nome_var):
    global contador_memoria
    if nome_var in tabela_simbolos:
        print(f"Erro Semântico: Variável '{nome_var}' já foi declarada!")
        return None
    tabela_simbolos[nome_var] = contador_memoria
    contador_memoria += 1
    return tabela_simbolos[nome_var]

def obter_endereco(nome_var):
    if nome_var not in tabela_simbolos:
        print(f"Erro Semântico: Variável '{nome_var}' sendo usada sem ser declarada!")
        return None
    return tabela_simbolos[nome_var]