import os
import sys
import time

def format_size(size_in_bytes):
    """Formatte la taille en Ko, Mo ou Go."""
    if size_in_bytes < 1024 ** 2:
        return f"{size_in_bytes / 1024:.2f} Ko"
    elif size_in_bytes < 1024 ** 3:
        return f"{size_in_bytes / (1024 ** 2):.2f} Mo"
    else:
        return f"{size_in_bytes / (1024 ** 3):.2f} Go"

def print_progress_bar(current, total, bar_length=50):
    """Affiche une barre de progression personnalisée."""
    percent = (current / total) * 100
    filled_length = int(bar_length * current // total)
    bar = '█' * filled_length + '-' * (bar_length - filled_length)
    sys.stdout.write(f'\rProgression : |{bar}| {percent:.2f}%')
    sys.stdout.flush()

def scan_disk(disk_path):
    """Scanne le disque et récupère les tailles des fichiers."""
    file_sizes = []
    total_files = 0
    total_size = 0  # Pour calculer la taille totale

    # Étape 1 : Compter le nombre total de fichiers
    print("Comptage des fichiers...")
    for root, dirs, files in os.walk(disk_path):
        total_files += len(files)

    if total_files == 0:
        print("Aucun fichier trouvé.")
        return [], 0

    print(f"Nombre total de fichiers à scanner : {total_files}")
    time.sleep(1)  # Pause pour lisibilité

    # Étape 2 : Scannage des fichiers avec barre de progression
    print("\nScannage en cours...")
    scanned_files = 0

    for root, dirs, files in os.walk(disk_path):
        for file in files:
            try:
                file_path = os.path.join(root, file)
                size = os.path.getsize(file_path)
                total_size += size  # Ajouter la taille du fichier au total
                file_sizes.append((file_path, size))
            except (PermissionError, FileNotFoundError):
                # Ignorer les erreurs d'accès
                pass
            scanned_files += 1
            print_progress_bar(scanned_files, total_files)

    print("\nScannage terminé.")
    return file_sizes, total_size

def save_to_file(file_list, total_size, save_path):
    """Enregistre les résultats et la taille totale dans un fichier .txt."""
    try:
        with open(save_path, 'w', encoding='utf-8') as f:
            f.write("===== FICHIERS CLASSES PAR TAILLE =====\n")
            for file_path, size in file_list:
                f.write(f"{format_size(size)} - {file_path}\n")
            
            # Écrire la taille totale à la fin
            f.write("\n===== TAILLE TOTALE DES FICHIERS =====\n")
            f.write(f"{format_size(total_size)}\n")
        print(f"\nRésultats enregistrés dans : {save_path}")
    except Exception as e:
        print(f"Erreur lors de l'enregistrement du fichier : {e}")

if __name__ == "__main__":
    # Étape 1 : Demander le chemin à scanner
    disk = input("Entrez la lettre du disque ou le chemin à scanner (ex: C:\\ ou /home): ").strip()

    # Vérifier si le chemin est valide
    if not os.path.exists(disk):
        print(f"Le chemin '{disk}' n'existe pas.")
        sys.exit(1)

    # Étape 2 : Lancer le scan
    files, total_size = scan_disk(disk)

    if files:
        # Étape 3 : Trier les fichiers par taille décroissante
        files.sort(key=lambda x: x[1], reverse=True)

        # Étape 4 : Afficher les résultats
        print("\n===== FICHIERS CLASSES PAR TAILLE =====")
        for file_path, size in files:
            print(f"{format_size(size)} - {file_path}")

        # Afficher la taille totale
        print("\n===== TAILLE TOTALE DES FICHIERS =====")
        print(format_size(total_size))

        # Étape 5 : Demander le chemin pour enregistrer le fichier
        save_path = input("\nEntrez le chemin complet pour enregistrer les résultats (ex: C:\\resultats.txt ou /home/user/resultats.txt): ").strip()

        # Étape 6 : Enregistrer les résultats dans le fichier
        save_to_file(files, total_size, save_path)
