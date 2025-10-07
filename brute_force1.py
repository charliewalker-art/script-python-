import itertools
import sys
import os


def matrix_print(text, attempt_count):
    """
    Affiche le texte en vert (style Matrix) sur fond noir,
    en ajoutant un saut de ligne pour que chaque tentative soit imprimée sur une nouvelle ligne.
    """
    print("\033[32m" + text + " (Tentative: {})".format(attempt_count) + "\033[0m")
    sys.stdout.flush()


def dictionary_attack(target, dictionary_file, display_interval=1):
    """
    Parcourt un fichier dictionnaire contenant des mots de passe.
    Si la chaîne cible est trouvée, retourne la chaîne et le nombre d'essais.
    Sinon, retourne None.
    """
    attempt_count = 0
    try:
        with open(dictionary_file, "r", encoding="utf-8") as f:
            for line in f:
                candidate = line.strip()
                attempt_count += 1
                if attempt_count % display_interval == 0:
                    matrix_print(candidate, attempt_count)
                if candidate == target:
                    return candidate, attempt_count
    except FileNotFoundError:
        print("Le fichier dictionnaire n'a pas été trouvé.")
    return None, attempt_count


def brute_force(target, charset, display_interval=1):
    """
    Génère toutes les combinaisons possibles de caractères pour des longueurs allant de 1 à len(target).
    Affiche chaque tentative (selon display_interval) et retourne la chaîne si trouvée.
    """
    attempt_count = 0
    for length in range(1, len(target) + 1):
        for candidate_tuple in itertools.product(charset, repeat=length):
            candidate = ''.join(candidate_tuple)
            attempt_count += 1
            if attempt_count % display_interval == 0:
                matrix_print(candidate, attempt_count)
            if candidate == target:
                return candidate, attempt_count
    return None, attempt_count


if __name__ == "__main__":
    # Efface l'écran pour un affichage optimal
    os.system('cls' if os.name == 'nt' else 'clear')

    target = input("Entrez la chaîne de caractères à trouver : ")
    dictionary_file = input(
        "Entrez le chemin vers le fichier dictionnaire (laisser vide pour forcer brute force) : ").strip()

    if dictionary_file:
        print("\nLancement de l'attaque par dictionnaire...\n")
        found, attempts = dictionary_attack(target, dictionary_file, display_interval=1)
        if found:
            print("\nChaîne trouvée dans le dictionnaire après {} essais : {}".format(attempts, found))
        else:
            print("\nLa chaîne n'a pas été trouvée dans le dictionnaire après {} essais.".format(attempts))
            print("Passage à la recherche par force brute...\n")
            # Définir le jeu de caractères pour l'attaque par force brute
            charset = "abcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"
            found, attempts = brute_force(target, charset, display_interval=1)
            if found:
                print("\nChaîne trouvée par force brute après {} essais : {}".format(attempts, found))
            else:
                print("\nLa chaîne n'a pas été trouvée par force brute après {} essais.".format(attempts))
    else:
        print("\nAucun dictionnaire fourni. Passage directement à la recherche par force brute...\n")
        charset = "abcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"
        found, attempts = brute_force(target, charset, display_interval=1)
        if found:
            print("\nChaîne trouvée par force brute après {} essais : {}".format(attempts, found))
        else:
            print("\nLa chaîne n'a pas été trouvée par force brute après {} essais.".format(attempts))
