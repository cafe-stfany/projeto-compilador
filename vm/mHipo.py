def executar_vm(linhas_codigo_objeto):
    memoria = {}
    pilha = []
    pc = 0  # Program Counter (Ponteiro do código)

    # Limpa quebras de linha e espaços extras
    instrucoes = [linha.strip() for list_item in linhas_codigo_objeto if (linha := list_item.strip())]

    while pc < len(instrucoes):
        partes = instrucoes[pc].split()
        comando = partes[0]
        argumento = partes[1] if len(partes) > 1 else None

        if comando == "INPP":
            pilha = []
            memoria = {}
        elif comando == "ALME":
            for _ in range(int(argumento)):
                proxima_posicao = len(memoria)
                memoria[proxima_posicao] = 0.0
        elif comando == "CRCT":
            pilha.append(float(argumento))
        elif comando == "CRVL":
            pilha.append(memoria[int(argumento)])
        elif comando == "ARMZ":
            valor = pilha.pop()
            memoria[int(argumento)] = valor
        elif comando == "LEIT":
            valor_lido = float(input("Entrada (lerDouble): "))
            pilha.append(valor_lido)
        elif comando == "IMPR":
            valor_topo = pilha.pop()
            print(f"Saída Máquina: {valor_topo}")
        elif comando == "ADIC":
            b = pilha.pop()
            a = pilha.pop()
            pilha.append(a + b)
        elif comando == "SUBT":
            b = pilha.pop()
            a = pilha.pop()
            pilha.append(a - b)
        elif comando == "CPMA":
            b = pilha.pop()
            a = pilha.pop()
            pilha.append(1.0 if a > b else 0.0)
        elif comando == "DSVI":
            pc = int(argumento)
            continue
        elif comando == "DSVF":
            condicao = pilha.pop()
            if condicao == 0.0: # Se falso, pula
                pc = int(argumento)
                continue
        elif comando == "PARA":
            break
        
        pc += 1