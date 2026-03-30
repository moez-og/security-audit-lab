#!/bin/bash
# setup_lab.sh – Configuration initiale du lab de sécurité
# Auteur : Moez Ouaghrem
# Usage : chmod +x setup_lab.sh && ./setup_lab.sh

echo "============================================="
echo "   HOME SECURITY AUDIT LAB – Setup Script"
echo "============================================="

# Vérification root
if [ "$EUID" -ne 0 ]; then
    echo "[!] Ce script doit être exécuté en root (sudo ./setup_lab.sh)"
    exit 1
fi

echo "[*] Mise à jour du système..."
apt-get update -q

echo "[*] Installation des outils nécessaires..."
apt-get install -y \
    nmap \
    nikto \
    wireshark \
    python3 \
    python3-pip \
    curl \
    wget \
    net-tools

echo "[*] Installation des modules Python..."
pip3 install requests python-nmap reportlab 2>/dev/null

echo "[*] Création de la structure des dossiers..."
mkdir -p reports screenshots scripts

echo "[*] Vérification des outils installés..."
echo ""
tools=("nmap" "nikto" "wireshark" "python3")
for tool in "${tools[@]}"; do
    if command -v "$tool" &>/dev/null; then
        echo "  [✓] $tool – OK"
    else
        echo "  [✗] $tool – NON TROUVÉ"
    fi
done

echo ""
echo "[✓] Setup terminé ! Le lab est prêt."
echo ""
echo "Pour démarrer un scan :"
echo "  python3 scripts/auto_scan.py --target <IP_CIBLE> --output reports/"
echo ""
echo "⚠️  RAPPEL : N'utilisez ce lab que sur vos propres machines virtuelles."
