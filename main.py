# MJUT
# main.py
import login

import pyfiglet
from colorama import init, Fore, Style

init()

titulo = pyfiglet.figlet_format("Maria Jose")

print(Fore.GREEN + titulo + Style.RESET_ALL)

def pantalla_inicio():
    print("===========CRUD=============")
    login.autenticar_usuario()

if __name__ == "__main__":
    pantalla_inicio()