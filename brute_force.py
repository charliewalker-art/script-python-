import itertools
import sys
import os


def matrix_print(text, attempt_count, display_interval=1000):
    """
    Affiche le texte en vert (style Matrix) sur fond noir,
    uniquement lorsque le nombre d'essais est un multiple de display_interval.
    """
    if attempt_count % display_interval == 0:
        sys.stdout.write("\033[32m" + text + "\033[0m\r")
        sys.stdout.flush()


def brute_force(target, charset, display_interval=1000):
    """
    Génère toutes les combinaisons possibles de caractères pour des longueurs allant
    de 1 à len(target) et affiche un indicateur de progression à intervalles réguliers.
    Si la chaîne recherchée est trouvée, la fonction retourne la chaîne ainsi que le nombre d'essais.
    """
    attempt_count = 0
    for length in range(1, len(target) + 1):
        for candidate_tuple in itertools.product(charset, repeat=length):
            candidate = ''.join(candidate_tuple)
            attempt_count += 1
            matrix_print(candidate, attempt_count, display_interval)
            if candidate == target:
                return candidate, attempt_count
    return None, attempt_count


if __name__ == "__main__":
    # Efface l'écran pour un effet Matrix optimal
    os.system('cls' if os.name == 'nt' else 'clear')
    target = input("Entrez la chaîne de caractères à trouver : ")
    # Jeu de caractères incluant lettres minuscules, chiffres et caractères spéciaux
    charset = "abcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"

    found, attempts = brute_force(target, charset, display_interval=1000)
    print("\n")
    if found:
        print("Chaîne trouvée après {} essais : {}".format(attempts, found))
    else:
        print("La chaîne n'a pas été trouvée après {} essais.".format(attempts))
