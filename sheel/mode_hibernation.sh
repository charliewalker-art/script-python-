#!/bin/bash

# Afficher une notification avant l'hibernation
notify-send "Hibernation" "Le système va entrer en hibernation dans 5 secondes..." -i system-shutdown

# Attendre quelques secondes avant d'hiberner (facultatif)
sleep 5

# Mettre le système en hibernation et vérifier si ça marche
if sudo systemctl hibernate; then
    notify-send "Hibernation" "Le système est en hibernation avec succès." -i system-shutdown
else
    notify-send "Erreur" "L'hibernation a échoué. Vérifiez la configuration." -i dialog-error
fi

