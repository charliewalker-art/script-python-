import subprocess
import random
import string
import time

def activer_wifi():
    try:
        subprocess.run(["nmcli", "radio", "wifi", "on"], check=True)
        print("Wi‑Fi activé.")
    except subprocess.CalledProcessError:
        print("Erreur lors de l'activation du Wi‑Fi.")

def afficher_reseaux():
    try:
        # Récupère uniquement le SSID en mode terse
        result = subprocess.run(
            ["nmcli", "-t", "-f", "SSID", "device", "wifi", "list"],
            capture_output=True,
            text=True,
            check=True
        )
        ssids = [ssid.strip() for ssid in result.stdout.splitlines() if ssid.strip()]
        print("Réseaux disponibles :")
        for idx, ssid in enumerate(ssids, 1):
            print(f"{idx}. {ssid}")
        return ssids
    except subprocess.CalledProcessError:
        print("Erreur lors de la récupération des réseaux.")
        return []

def generate_password(length=10):
    # Construit une chaîne contenant lettres, chiffres et caractères spéciaux
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

def se_connecter_wifi(ssid, password):
    try:
        result = subprocess.run(
            ["nmcli", "device", "wifi", "connect", ssid, "password", password],
            capture_output=True,
            text=True,
            check=True
        )
        print("Connexion réussie !")
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("Erreur lors de la connexion avec le mot de passe fourni.")
        print(e.stderr)
        return False

if __name__ == "__main__":
    activer_wifi()
    ssids = afficher_reseaux()
    if ssids:
        choix = input("Entrez le numéro du réseau auquel vous souhaitez vous connecter : ")
        try:
            index = int(choix) - 1
            if 0 <= index < len(ssids):
                selected_ssid = ssids[index]
                print(f"Réseau sélectionné : {selected_ssid}")
                mode = input("Voulez-vous activer le mode automatique de tentative de connexion ? (oui/non) : ").strip().lower()
                automatic_mode = (mode == "oui")
                connected = False
                while not connected:
                    if automatic_mode:
                        # En mode automatique, on génère et tente le mot de passe suggéré sans intervention
                        password = generate_password(10)
                        print(f"Tentative avec le mot de passe suggéré : {password}")
                    else:
                        # En mode manuel, on laisse l'utilisateur saisir son mot de passe ou appuyer sur Entrée pour utiliser la suggestion
                        user_password = input(f"Entrez le mot de passe pour le réseau '{selected_ssid}' (ou appuyez sur Entrée pour utiliser une suggestion) : ")
                        if user_password == "":
                            password = generate_password(10)
                            print(f"Mot de passe suggéré : {password}")
                        else:
                            password = user_password
                    connected = se_connecter_wifi(selected_ssid, password)
                    if not connected:
                        print("Connexion échouée, nouvelle tentative dans 2 secondes...\n")
                        time.sleep(1)
                print("Connexion établie avec succès.")
            else:
                print("Choix invalide.")
        except ValueError:
            print("Veuillez entrer un numéro valide.")
    else:
        print("Aucun réseau trouvé.")
