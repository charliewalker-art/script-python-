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
    percent = (current / total) * 100 if total != 0 else 100
    filled_length = int(bar_length * current // total) if total != 0 else bar_length
    bar = '█' * filled_length + '-' * (bar_length - filled_length)
    sys.stdout.write(f'\rProgression : |{bar}| {percent:.2f}%')
    sys.stdout.flush()

def scan_folders(disk_path):
    """Scanne et calcule la taille des dossiers et sous-dossiers uniquement."""
    folder_sizes = {}
    total_folders = 0

    # Étape 1 : Compter le nombre total de dossiers pour la barre de progression
    print("Comptage des dossiers...")
    for root, dirs, _ in os.walk(disk_path):
        total_folders += len(dirs) + 1  # Inclure le dossier courant

    if total_folders == 0:
        print("Aucun dossier trouvé.")
        return {}

    print(f"Nombre total de dossiers à scanner : {total_folders}")
    time.sleep(1)

    # Étape 2 : Calcul des tailles des dossiers
    print("\nScannage des dossiers en cours...")
    scanned_folders = 0

    for root, dirs, files in os.walk(disk_path, topdown=False):
        total_size = 0
        for file in files:
            try:
                file_path = os.path.join(root, file)
                total_size += os.path.getsize(file_path)
            except (PermissionError, FileNotFoundError):
                pass
        
        # Ajouter la taille des sous-dossiers
        for d in dirs:
            subfolder = os.path.join(root, d)
            total_size += folder_sizes.get(subfolder, 0)
        
        folder_sizes[root] = total_size
        scanned_folders += 1
        print_progress_bar(scanned_folders, total_folders)

    print("\nScannage terminé.")
    return folder_sizes

def save_to_file(folder_sizes, save_path):
    """Enregistre les tailles des dossiers dans un fichier .txt."""
    try:
        with open(save_path, 'w', encoding='utf-8') as f:
            f.write("===== DOSSIERS ET SOUS-DOSSIERS CLASSES PAR TAILLE =====\n")
            for folder, size in sorted(folder_sizes.items(), key=lambda x: x[1], reverse=True):
                f.write(f"{format_size(size)} - {folder}\n")
        print(f"\nRésultats enregistrés dans : {save_path}")
    except Exception as e:
        print(f"Erreur lors de l'enregistrement du fichier : {e}")

if __name__ == "__main__":
    # Étape 1 : Demander le chemin à scanner
    disk = input("Entrez le chemin à scanner (ex: C:\\ ou /home): ").strip()

    if not os.path.exists(disk):
        print(f"Le chemin '{disk}' n'existe pas.")
        sys.exit(1)

    # Étape 2 : Scanner les dossiers
    folders = scan_folders(disk)

    if folders:
        # Étape 3 : Afficher les tailles des dossiers
        print("\n===== DOSSIERS ET SOUS-DOSSIERS CLASSES PAR TAILLE =====")
        for folder, size in sorted(folders.items(), key=lambda x: x[1], reverse=True):
            print(f"{format_size(size)} - {folder}")

        # Étape 4 : Enregistrer les résultats
        save_path = input("\nEntrez le chemin pour enregistrer les résultats (ex: /home/user/resultats.txt): ").strip()
        save_to_file(folders, save_path)
