#!/usr/bin/env python3
"""
vuln_parser.py – Parseur de résultats Nmap
Auteur : Moez Ouaghrem
Description : Parse un fichier de sortie Nmap et extrait les ports ouverts,
              services détectés et vulnérabilités potentielles.
Usage : python3 vuln_parser.py --input reports/nmap_full_scan.txt
"""

import argparse
import re


def parse_nmap(filepath):
    """Parse un fichier Nmap et extrait les informations clés."""
    open_ports = []
    vulnerabilities = []

    with open(filepath, "r") as f:
        lines = f.readlines()

    for line in lines:
        # Détecter les ports ouverts
        port_match = re.match(r"(\d+)/(tcp|udp)\s+open\s+(\S+)\s*(.*)", line)
        if port_match:
            open_ports.append({
                "port": port_match.group(1),
                "protocol": port_match.group(2),
                "service": port_match.group(3),
                "version": port_match.group(4).strip()
            })

        # Détecter les CVE mentionnés
        cve_match = re.findall(r"CVE-\d{4}-\d+", line)
        for cve in cve_match:
            if cve not in vulnerabilities:
                vulnerabilities.append(cve)

    return open_ports, vulnerabilities


def display_report(open_ports, vulnerabilities):
    """Affiche un résumé formaté."""
    print("\n" + "=" * 60)
    print("         RAPPORT D'ANALYSE – NMAP PARSER")
    print("=" * 60)

    print(f"\n📡 PORTS OUVERTS ({len(open_ports)} détectés) :")
    print("-" * 60)
    for p in open_ports:
        print(f"  [{p['port']}/{p['protocol']}] {p['service']:15} {p['version']}")

    if vulnerabilities:
        print(f"\n⚠️  VULNÉRABILITÉS CVE DÉTECTÉES ({len(vulnerabilities)}) :")
        print("-" * 60)
        for cve in vulnerabilities:
            print(f"  → {cve}")
    else:
        print("\n✅ Aucun CVE directement détecté dans le fichier Nmap.")

    print("\n💡 RECOMMANDATIONS GÉNÉRALES :")
    print("-" * 60)
    recommendations = [
        "Mettre à jour les services exposés vers les dernières versions",
        "Fermer les ports non utilisés via le pare-feu",
        "Désactiver FTP/Telnet – utiliser SSH/SFTP à la place",
        "Appliquer les correctifs de sécurité (patch management)",
        "Surveiller les logs avec un outil SIEM"
    ]
    for i, rec in enumerate(recommendations, 1):
        print(f"  {i}. {rec}")
    print()


def main():
    parser = argparse.ArgumentParser(description="Parseur de résultats Nmap")
    parser.add_argument("--input", required=True, help="Fichier Nmap à analyser")
    args = parser.parse_args()

    print(f"[*] Analyse de : {args.input}")
    open_ports, vulnerabilities = parse_nmap(args.input)
    display_report(open_ports, vulnerabilities)


if __name__ == "__main__":
    main()
