# Projeto Compilador Mini-Java e Máquina Virtual Hipotética

Este projeto consiste no desenvolvimento de um Compilador para a linguagem fictícia **Mini-Java** integrado a uma **Máquina Virtual Hipotética (M.H.)**. O projeto é dividido de forma modular em duas fases principais: Compilação (Léxico, Sintático e Semântico) e Execução.

## 🚀 Estrutura do Projeto

O projeto foi organizado de forma modular seguindo boas práticas de arquitetura de software:

- `main.py`: O ponto de entrada principal do programa que gerencia as operações de compilação e execução.
- `analisadores/`: Diretório contendo os módulos da Fase 1.
  - `analisadorLexico.py`: Faz a tokenização do código fonte Java.
  - `analisadorSintatico.py`: Valida a sintaxe usando a técnica de Descida Recursiva.
  - `analisadorSemantico.py`: Gerencia a Tabela de Símbolos e os endereços de memória.
- `vm/`: Diretório contendo os módulos da Fase 2.
  - `mHipo.py`: O interpretador da máquina virtual baseado em arquitetura de pilha.
- `.gitignore`: Arquivo para evitar o envio de arquivos temporários e caches do Python (`__pycache__`).

## 🛠️ Como Executar o Projeto

Para testar o projeto no terminal, utilize a sequência de comandos abaixo a partir da raiz:

### 1. Fase de Compilação (Geração do Código Objeto)
Lê o arquivo fonte em Mini-Java, valida todas as regras gramaticais e gera as instruções de máquina.
```bash
python main.py compile mini-java-exemplo.java codigo-objeto-gerado.txt



## 🤖 Tecnologias e Ferramentas de Suporte
- **Linguagem:** Python 3.x
- **Ambiente de Desenvolvimento:** VS Code
- **Suporte de IA:** Ferramentas de IA generativa foram utilizadas como assistentes de programação e monitoria virtual para auxiliar na arquitetura modular do projeto, depuração de expressões regulares no analisador léxico e estruturação lógica do algoritmo de *backpatching* no analisador sintático.