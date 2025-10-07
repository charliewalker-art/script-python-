#!/bin/bash
# Ce script lance VirtualBox et ferme tous les programmes non essentiels appartenant à l'utilisateur actuel.
# ATTENTION: Vérifiez et modifiez la liste des programmes importants avant utilisation !

# Lancer VirtualBox en arrière-plan
echo "Lancement de VirtualBox..."
nohup virtualbox &

# Petite pause pour laisser le temps à VirtualBox de démarrer
sleep 5

# Définition de la liste des processus importants à ne pas fermer.
# Ajoutez ici le nom des processus que vous souhaitez conserver (exemple : le terminal, ssh, etc.)
IMPORTANT_PROCESSES=("bash" "virtualbox" "ssh" "dbus-daemon" "pulseaudio" "Xorg" "gnome-shell" "nohup" "gnome-terminal")

echo "Fermeture des programmes non essentiels pour l'utilisateur $USER..."

# Boucle sur les processus appartenant à l'utilisateur actuel
for pid in $(ps -u "$USER" -o pid=); do
    procname=$(ps -p "$pid" -o comm=)
    skip=false
    # Vérifie si le processus est dans la whitelist
    for imp in "${IMPORTANT_PROCESSES[@]}"; do
        if [[ "$procname" == "$imp" ]]; then
            skip=true
            break
        fi
    done
    # Si le processus n'est pas considéré comme important, on le ferme
    if [ "$skip" = false ]; then
        echo "Fermeture de $procname (PID: $pid)"
        kill "$pid" 2>/dev/null
    fi
done

echo "Script terminé."
