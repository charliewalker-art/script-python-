#!/bin/bash

# Seuil en Ko pour 4 Mo
SEUIL=$((4 * 1024))

# Whitelist des programmes indispensables
whitelist=(
  firefox
  gnome-terminal
  xterm
  konsole
  VirtualBox    # le binaire principal
  VBoxHeadless  # VM headless
  VBoxSVC       # service VirtualBox
  VirtualBoxVM  # processus VM
)

echo "🔍 Recherche des processus > 4 Mo de RAM..."
echo

# Récupère PID, nom de commande et RSS (Ko) pour ceux au-dessus du seuil
mapfile -t procs < <(ps -eo pid,comm,rss --no-headers | awk -v s="$SEUIL" '$3 > s')

for entry in "${procs[@]}"; do
  pid=$(awk '{print $1}' <<< "$entry")
  cmd=$(awk '{print $2}' <<< "$entry")
  rss_kb=$(awk '{print $3}' <<< "$entry")
  rss_mb=$(awk -v k="$rss_kb" 'BEGIN { printf "%.2f", k/1024 }')

  # Détection de l’essentiel
  indispensable=false
  for w in "${whitelist[@]}"; do
    if [[ "$cmd" == "$w"* ]]; then
      indispensable=true
      break
    fi
  done

  # Affichage et action
  if $indispensable; then
    echo "✅ PID=$pid | $cmd | ${rss_mb} Mo → conservé (indispensable)"
  else
    echo -n "🛑 PID=$pid | $cmd | ${rss_mb} Mo → tué… "
    if sudo kill "$pid" 2>/dev/null; then
      echo "OK"
    else
      echo "Échec (permissions ou déjà arrêté)"
    fi
  fi
done

echo
echo "🎯 Nettoyage terminé."
