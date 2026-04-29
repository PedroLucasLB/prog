import threading
import random
import time
import sys

# Código ANSI para cor verde e reset
VERDE = "\033[92m"
RESET = "\033[0m"

rodando = True

def imprimir_zeros_e_uns():
    global rodando
    while rodando:
        bits = "".join(random.choice("01") for _ in range(80))
        print(f"{VERDE}{bits}{RESET}")
        time.sleep(0.05)

# Thread para imprimir sem parar
thread = threading.Thread(target=imprimir_zeros_e_uns)
thread.start()

# Espera o Enter para parar
input("Pressione Enter para parar...\n")
rodando = False

# Garante que a thread termine
thread.join()
sys.exit()