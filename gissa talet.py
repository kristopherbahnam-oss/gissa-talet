'''
gissa talet.PY: Ett spel som ber dig skriva olika tal och sedan måste du gissa rätt 

__author__  = "kristopher bahnam"
__version__ = "1.0.0"
__email__   = "Kristopher.bahnam@elev.ga.dbgy.se"
'''

import random

class bcolors:
    PURPLE = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    DEFAULT = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def play():
    print(f"{bcolors.CYAN}\nVälkommen till Gissa Talet!{bcolors.DEFAULT}")
    print(f"{bcolors.YELLOW}Jag tänker på ett tal mellan 1 och 100. Du har 7 försök.\n{bcolors.DEFAULT}")

    secret_number = random.randint(1, 100)
    attempts = 7

    while attempts > 0:
        guess = input(f"{bcolors.BLUE}({attempts} försök kvar) Din gissning:{bcolors.DEFAULT} ")

        if guess.lower() == "quit":
            print(f"{bcolors.PURPLE}Spelet avslutas. Tack för att du spelade!{bcolors.DEFAULT}")
            return False

        if not guess.isdigit():
            print(f"{bcolors.RED}Fel: Du får bara skriva siffror mellan 1 och 100!\n{bcolors.DEFAULT}")
            continue

        guess = int(guess)

        if guess == secret_number:
            print(f"{bcolors.GREEN} 👌Rätt! Talet var {secret_number}.\n{bcolors.DEFAULT}")
            break

        if guess < secret_number:
            print(f"{bcolors.YELLOW}❌För lågt.\n{bcolors.DEFAULT}")
        else:
            print(f"{bcolors.RED}För högt.\n{bcolors.DEFAULT}")

        attempts -= 1
    else:
        print(f"{bcolors.RED}Slut på försök! Talet var {secret_number}.\n{bcolors.DEFAULT}")
    
    return input(f"{bcolors.CYAN}Spela igen? (j/n): {bcolors.DEFAULT}").lower() == "j"

if __name__ == "__main__":
    while play():
        pass
    print(f"{bcolors.PURPLE}Hejdå!😢{bcolors.DEFAULT}")
