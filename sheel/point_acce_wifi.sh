#!/bin/bash

# Interface connectée à Internet (modifie si besoin)
INTERNET_IF="eth0"

# Interfaces VBox à partager
VBOXNET_INTERFACES=("vboxnet0" "vboxnet1")

echo "[+] Activation des interfaces VBox..."
for IFACE in "${VBOXNET_INTERFACES[@]}"; do
    sudo ip link set "$IFACE" up
    echo "    -> $IFACE activée"
done

echo "[+] Activation du routage IPv4..."
sudo sysctl -w net.ipv4.ip_forward=1
sudo sed -i 's/^#net.ipv4.ip_forward=1/net.ipv4.ip_forward=1/' /etc/sysctl.conf

echo "[+] Configuration du partage NAT..."
sudo iptables -t nat -F
sudo iptables -F
sudo iptables -X

# Appliquer le NAT uniquement pour les interfaces VBox
for IFACE in "${VBOXNET_INTERFACES[@]}"; do
    sudo iptables -t nat -A POSTROUTING -o "$INTERNET_IF" -j MASQUERADE
    sudo iptables -A FORWARD -i "$INTERNET_IF" -o "$IFACE" -m state --state RELATED,ESTABLISHED -j ACCEPT
    sudo iptables -A FORWARD -i "$IFACE" -o "$INTERNET_IF" -j ACCEPT
    echo "    -> Partage activé pour $IFACE"
done

echo "[✔] Point d’accès activé pour VBoxnet0 et VBoxnet1."
