import sys
from analisadores. analisadorLexico import lexer
from analisadores.analisadorSintatico import compilar
from vm.mHipo import executar_vm

if __name__ == "__main__":
    op = sys.argv[1]

    if op == "compile":
        arq_in = sys.argv[2]
        arq_out = sys.argv[3]
        
        with open(arq_in, 'r') as f:
            texto_codigo = f.read()
            
        # 1. Léxico vira lista de dicionários
        lista_tokens = lexer(texto_codigo)
        
        # 2. Sintático e Semântico geram o código objeto
        resultado_objeto = compilar(lista_tokens)
        
        with open(arq_out, 'w') as f:
            for instr in resultado_objeto:
                f.write(f"{instr}\n")
        print("Código Compilado com Sucesso!")

    elif op == "run":
        arq_obj = sys.argv[2]
        with open(arq_obj, 'r') as f:
            linhas = f.readlines()
            
        executar_vm(linhas)