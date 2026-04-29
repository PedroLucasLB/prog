import threading
import random
import time
import sys
import os

VERDE = "\033[92m"
VERDE_CLARO = "\033[32;1m"
RESET = "\033[0m"
PISCAR = "\033[5m"

rodando = True

mensagens_fake = [
    "Inicializando módulos do Kernel...",
    "Conectando ao nó remoto...",
    "Bypass de firewall em andamento...",
    "Injetando pacotes no sistema...",
    "Acesso root concedido",
    "Decodificando hashes SHA-256...",
    "Estabelecendo túnel criptografado...",
]

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

def digitar_texto(texto, cor=VERDE_CLARO):
    for c in texto:
        if not rodando:
            return
        print(f"{cor}{c}{RESET}", end="", flush=True)
        time.sleep(0.03)
    print()

def chuva_matrix():
    global rodando
    largura = 80
    while rodando:
        linha = "".join(random.choice("01") for _ in range(largura))
        print(f"{VERDE}{linha}{RESET}")
        time.sleep(random.uniform(0.02, 0.08))

def mensagens_hacker():
    global rodando
    while rodando:
        msg = random.choice(mensagens_fake)
        digitar_texto(f"> {msg}")
        time.sleep(random.uniform(0.5, 1.5))

def cursor_piscando():
    global rodando
    while rodando:
        print(f"{PISCAR}{VERDE}_ {RESET}", end="\r", flush=True)
        time.sleep(0.7)

# ---- MAIN ----
limpar_tela()
digitar_texto(">>> ACESSO AO SISTEMA INICIADO <<<\n", VERDE_CLARO)

threads = [
    threading.Thread(target=chuva_matrix),
    threading.Thread(target=mensagens_hacker),
    threading.Thread(target=cursor_piscando),
]

for t in threads:
    t.start()

input("\nPressione Enter para encerrar...\n")
rodando = False

for t in threads:
    t.join()

print(f"{VERDE_CLARO}Sessão finalizada. Logs criptografados.{RESET}")
sys.exit()
