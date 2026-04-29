import threading
import random
import time
import os
import sys
import string

VERDE = "\033[92m"
VERDE_CLARO = "\033[32;1m"
RESET = "\033[0m"

rodando = True

mensagens_intrusao = [
    "[+] Escaneando portas abertas...",
    "[+] Porta 22 aberta — handshake aceito",
    "[+] Injetando payload...",
    "[+] Dumpeando memória do sistema...",
    "[+] Escalonando privilégios...",
    "[+] Acesso root SIMULADO concedido",
    "[+] Extraindo buffer de dados...",
]

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def gerar_hex_dump():
    endereco = random.randint(0x1000, 0xFFFF)
    bytes_hex = [f"{random.randint(0,255):02X}" for _ in range(16)]
    ascii_repr = "".join(
        random.choice(string.printable[:62]) if random.random() > 0.3 else "."
        for _ in range(16)
    )
    return f"{endereco:08X}  {' '.join(bytes_hex)}  |{ascii_repr}|"

def dump_hex_loop():
    global rodando
    while rodando:
        print(f"{VERDE}{gerar_hex_dump()}{RESET}")
        time.sleep(0.05)

def mensagens_loop():
    global rodando
    while rodando:
        msg = random.choice(mensagens_intrusao)
        print(f"{VERDE_CLARO}{msg}{RESET}")
        time.sleep(random.uniform(0.5, 1.2))

def barra_progresso():
    global rodando
    progresso = 0
    while rodando and progresso <= 100:
        barra = "#" * (progresso // 5)
        print(f"{VERDE_CLARO}[{barra:<20}] {progresso}%{RESET}", end="\r")
        progresso += random.randint(1, 3)
        time.sleep(0.3)

# ---- MAIN ----
limpar()

print(f"""{VERDE_CLARO}
┌─────────────────────────────────────────────┐
│   SISTEMA REMOTO DETECTADO — ACESSO INICIADO │
│          STATUS: NÃO AUTORIZADO              │
└─────────────────────────────────────────────┘
{RESET}
""")

threads = [
    threading.Thread(target=dump_hex_loop),
    threading.Thread(target=mensagens_loop),
    threading.Thread(target=barra_progresso),
]

for t in threads:
    t.start()

input("\nPressione Enter para encerrar a simulação...\n")
rodando = False

for t in threads:
    t.join()

print(f"\n{VERDE_CLARO}Conexão encerrada. Logs descartados.{RESET}")
sys.exit()
