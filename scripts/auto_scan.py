#!/usr/bin/env python3
"""
auto_scan.py – Automatisation du scan de sécurité réseau
Auteur : Moez Ouaghrem
Description : Lance un scan Nmap complet sur la cible et génère un rapport JSON structuré.
Usage : python3 auto_scan.py --target <IP> --output <dossier>
"""

import subprocess
import argparse
import json
import os
from datetime import datetime


def run_nmap(target, output_dir):
    """Lance un scan Nmap complet et sauvegarde les résultats."""
    print(f"[*] Démarrage du scan Nmap sur {target}...")
    output_file = os.path.join(output_dir, "nmap_full_scan.txt")
    cmd = [
        "nmap", "-sV", "-O", "-A",
        "--script", "vuln",
        "-oN", output_file,
        target
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(f"[+] Scan Nmap terminé → {output_file}")
    return result.stdout


def run_nikto(target, output_dir):
    """Lance un scan Nikto sur le serveur web de la cible."""
    print(f"[*] Démarrage du scan Nikto sur http://{target}...")
    output_file = os.path.join(output_dir, "nikto_report.txt")
    cmd = ["nikto", "-h", f"http://{target}", "-output", output_file]
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(f"[+] Scan Nikto terminé → {output_file}")
    return result.stdout


def generate_report(target, output_dir, nmap_output, nikto_output):
    """Génère un rapport JSON structuré."""
    report = {
        "metadata": {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "target": target,
            "auditor": "Moez Ouaghrem",
            "tool_version": "auto_scan.py v1.0"
        },
        "scan_summary": {
            "nmap_lines": len(nmap_output.splitlines()),
            "nikto_lines": len(nikto_output.splitlines()),
            "status": "completed"
        },
        "recommendations": [
            "Mettre à jour tous les services détectés vers leurs dernières versions",
            "Désactiver les services non utilisés (FTP, Telnet...)",
            "Appliquer le principe du moindre privilège",
            "Configurer un pare-feu pour filtrer les ports non nécessaires",
            "Activer les logs système et mettre en place un SIEM"
        ]
    }
    report_file = os.path.join(output_dir, "scan_report.json")
    with open(report_file, "w") as f:
        json.dump(report, f, indent=4, ensure_ascii=False)
    print(f"[+] Rapport JSON généré → {report_file}")
    return report


def main():
    parser = argparse.ArgumentParser(description="Automatisation du scan de sécurité")
    parser.add_argument("--target", required=True, help="Adresse IP de la cible")
    parser.add_argument("--output", default="reports", help="Dossier de sortie")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)

    print("=" * 50)
    print("   HOME SECURITY AUDIT LAB – Auto Scanner")
    print("=" * 50)

    nmap_out = run_nmap(args.target, args.output)
    nikto_out = run_nikto(args.target, args.output)
    report = generate_report(args.target, args.output, nmap_out, nikto_out)

    print("\n[✓] Audit terminé avec succès !")
    print(f"[✓] Résultats sauvegardés dans : {args.output}/")


if __name__ == "__main__":
    main()
