import sys
from analisadores.analisadorLexico import lexer
from analisadores.analisadorSintatico import compilar
import vm.mHipo as maquina_virtual  # Importa o arquivo inteiro como um módulo

if __name__ == "__main__":
    # Verifica se o usuário digitou os argumentos corretos
    if len(sys.argv) < 2:
        print("Uso correto:")
        print("  python main.py compile <arquivo.java> <saida.txt>")
        print("  python main.py run <arquivo_objeto.txt>")
        sys.exit(1)

    op = sys.argv[1]

    if op == "compile":
        arq_in = sys.argv[2]
        arq_out = sys.argv[3]

        with open(arq_in, 'r') as f:
            texto_codigo = f.read()

        # 1. Executa o Léxico
        lista_tokens = lexer(texto_codigo)

        # 2. Executa o Sintático/Semântico
        resultado_objeto = compilar(lista_tokens)

        # 3. Grava o arquivo objeto
        with open(arq_out, 'w') as f:
            for instr in resultado_objeto:
                f.write(f"{instr}\n")
        print("Código Compilado com Sucesso!")

    elif op == "run":
        arq_obj = sys.argv[2]
        with open(arq_obj, 'r') as f:
            linhas = f.readlines()

        # Tenta detectar qual o nome da função dentro de mHipo e executa automaticamente
        if hasattr(maquina_virtual, 'executar_vm'):
            maquina_virtual.executar_vm(linhas)
        elif hasattr(maquina_virtual, 'executar'):
            maquina_virtual.executar(linhas)
        elif hasattr(maquina_virtual, 'main'):
            maquina_virtual.main(linhas)
        else:
            print("Erro: Não encontrei a função de execução dentro de vm/mHipo.py")