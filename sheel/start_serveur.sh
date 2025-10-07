#!/bin/bash

while true; do
    clear
    echo "==============================="
    echo "  Bienvenue sur Serveur WAMP  "
    echo "==============================="
    echo "1 - Démarrer le serveur Apache et MySQL"
    echo "2 - Redémarrer le serveur"
    echo "3 - Éteindre le serveur"
    echo "4 - Quitter"
    echo "==============================="
    read -p "Choisissez une option (1, 2, 3 ou 4) : " choix

    case $choix in
        1)
            sudo systemctl start apache2
            sudo systemctl start mysql
            notify-send "Serveur démarré" "Apache et MySQL ont été démarrés avec succès."
            echo "Serveur Apache et MySQL démarrés."
            ;;
        2)
            sudo systemctl restart apache2
            sudo systemctl restart mysql
            notify-send "Serveur redémarré" "Apache et MySQL ont été redémarrés avec succès."
            echo "Serveur Apache et MySQL redémarrés."
            ;;
        3)
            sudo systemctl stop apache2
            sudo systemctl stop mysql
            notify-send "Serveur arrêté" "Apache et MySQL ont été arrêtés avec succès."
            echo "Serveur Apache et MySQL arrêtés."
            ;;
        4)
            echo "Fermeture du script..."
            exit 0
            ;;
        *)
            echo "Entrée invalide. Veuillez choisir 1, 2, 3 ou 4."
            ;;
    esac

    read -p "Appuyez sur Entrée pour continuer..."
done

