#!/bin/bash

# Taille de RAM à précharger en Mo (par exemple 3000 pour 3 Go)
RAM_LOAD_MB=3000

echo "Remplissage de la RAM avec $RAM_LOAD_MB Mo pour activer le swap..."

# Alloue temporairement de la mémoire pour forcer le swap
stress-ng --vm 1 --vm-bytes ${RAM_LOAD_MB}M --vm-keep -t 30s

echo "Lancement de VirtualBox..."
virtualbox &

# Attendre 10 secondes pour laisser VirtualBox démarrer
sleep 10

# Afficher l'utilisation du swap
free -h
