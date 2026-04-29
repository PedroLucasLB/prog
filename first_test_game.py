import os
import time
import sys

VERDE = "\033[92m"
VERDE_CLARO = "\033[32;1m"
VERMELHO = "\033[91m"
RESET = "\033[0m"

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def digitar(texto, delay=0.03):
    for c in texto:
        print(f"{VERDE_CLARO}{c}{RESET}", end="", flush=True)
        time.sleep(delay)
    print()

def erro(msg):
    print(f"{VERMELHO}✖ {msg}{RESET}")
    time.sleep(1.5)

def sucesso(msg):
    print(f"{VERDE}✔ {msg}{RESET}")
    time.sleep(1.5)

def desafio(titulo, historia, instrucao, resposta_correta):
    limpar()
    digitar(f"[ {titulo} ]\n")
    digitar(historia + "\n")
    digitar(instrucao + "\n")

    codigo = input(f"{VERDE}> {RESET}")

    if codigo.strip() == resposta_correta:
        sucesso("Acesso liberado.")
        return True
    else:
        erro("Código incorreto. Sistema bloqueado.")
        return False

# ---------------- GAME ----------------

limpar()
digitar("INICIANDO TREINAMENTO PYTHON HACKER...\n")
time.sleep(1)

# LEVEL 1 – Variáveis
if not desafio(
    "SISTEMA 01",
    "Firewall detectado. O sistema pede uma senha.",
    "Crie uma variável senha com o valor 'python'\nExemplo: senha = 'valor'",
    "senha = 'python'"
):
    sys.exit()

# LEVEL 2 – print
if not desafio(
    "SISTEMA 02",
    "Console remoto aberto.",
    "Use print para exibir: ACESSO CONCEDIDO",
    "print('ACESSO CONCEDIDO')"
):
    sys.exit()

# LEVEL 3 – Condicional
limpar()
digitar("[ SISTEMA 03 ]\n")
digitar("O sistema valida se o usuário é admin.\n")
digitar("Complete a condição corretamente:\n")
digitar("usuario = 'admin'\n")
digitar("if usuario == 'admin':\n    print('OK')\n")

codigo = input(f"{VERDE}> {RESET}")

if "usuario" in codigo and "if" in codigo:
    sucesso("Permissões elevadas.")
else:
    erro("Falha na verificação.")
    sys.exit()

# LEVEL 4 – Loop
if not desafio(
    "SISTEMA 04",
    "Dump de dados exige repetição.",
    "Crie um loop for que imprima '0' cinco vezes\nExemplo: for i in range(x):",
    "for i in range(5): print('0')"
):
    sys.exit()

# FINAL
limpar()
digitar("████████████████████████████████████████")
digitar(" ACESSO TOTAL AO SISTEMA SIMULADO")
digitar(" TREINAMENTO PYTHON CONCLUÍDO ")
digitar("████████████████████████████████████████\n")
digitar("Você aprendeu fundamentos reais de Python.")
digitar("Próximo nível desbloqueável em breve...")
