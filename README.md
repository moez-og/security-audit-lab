# 🔐 Home Security Audit Lab

> **Projet personnel** – Simulation d'un audit de sécurité réseau en environnement virtuel isolé.  
> Objectif : reproduire les étapes d'un audit de sécurité professionnel (scan, détection de vulnérabilités, patch management, rapport technique).

---

## 📌 Contexte

Ce lab a été conçu pour pratiquer les techniques d'audit de sécurité dans un environnement **100% local et légal**.  
Il simule un réseau d'entreprise avec une machine attaquante (**Kali Linux**) et une machine cible volontairement vulnérable (**Metasploitable 2**).

---

## 🏗️ Architecture du Lab

```
┌─────────────────────────────────────────┐
│           VirtualBox – Réseau Interne   │
│                                         │
│  ┌──────────────┐    ┌───────────────┐  │
│  │  Kali Linux  │───▶│ Metasploitable│  │
│  │  (Auditeur)  │    │  2 (Cible)    │  │
│  │ 192.168.56.1 │    │ 192.168.56.10 │  │
│  └──────────────┘    └───────────────┘  │
└─────────────────────────────────────────┘
```

| Machine | OS | Rôle | IP |
|---|---|---|---|
| Attaquant | Kali Linux 2024 | Auditeur / Pentesteur | 192.168.56.1 |
| Cible | Metasploitable 2 | Système vulnérable (intentionnel) | 192.168.56.10 |

---

## 🛠️ Outils Utilisés

| Outil | Usage |
|---|---|
| **Nmap** | Scan des ports, services et OS |
| **Nikto** | Scan de vulnérabilités web |
| **Nessus Essentials** | Audit complet des vulnérabilités |
| **Metasploit Framework** | Exploitation contrôlée (proof-of-concept) |
| **Wireshark** | Analyse du trafic réseau |
| **Python 3** | Automatisation des scans (scripts custom) |

---

## 📋 Étapes de l'Audit

### Phase 1 – Reconnaissance
```bash
# Découverte des hôtes actifs sur le réseau
nmap -sn 192.168.56.0/24

# Scan complet des ports + détection de services et OS
nmap -sV -O -A 192.168.56.10 -oN reports/nmap_full_scan.txt
```

### Phase 2 – Scan de Vulnérabilités
```bash
# Scan web avec Nikto
nikto -h http://192.168.56.10 -output reports/nikto_report.txt

# Script Python d'automatisation (voir scripts/auto_scan.py)
python3 scripts/auto_scan.py --target 192.168.56.10
```

### Phase 3 – Analyse des Résultats
- Identification et classification des vulnérabilités (CVE)
- Évaluation du niveau de risque (Critical / High / Medium / Low)
- Corrélation avec la base de données NVD (National Vulnerability Database)

### Phase 4 – Patch Management
- Proposition de correctifs pour chaque vulnérabilité détectée
- Priorisation selon le score CVSS
- Plan de remédiation documenté

### Phase 5 – Rapport Technique
- Rédaction d'un rapport d'audit complet (voir `reports/audit_report.md`)
- Executive Summary pour non-techniciens
- Recommandations et bonnes pratiques

---

## 📁 Structure du Projet

```
security-audit-lab/
│
├── README.md                    # Ce fichier
│
├── reports/
│   ├── audit_report.md          # Rapport technique complet
│   ├── nmap_full_scan.txt       # Résultats bruts Nmap
│   └── nikto_report.txt         # Résultats bruts Nikto
│
├── scripts/
│   ├── auto_scan.py             # Script d'automatisation du scan
│   ├── vuln_parser.py           # Parseur de résultats Nmap/Nikto
│   └── setup_lab.sh             # Script de configuration du lab
│
└── screenshots/                 # Captures d'écran des étapes clés
```

---

## 🚀 Reproduire le Lab

### Prérequis
- VirtualBox (6.1+)
- Kali Linux VM : [télécharger ici](https://www.kali.org/get-kali/#kali-virtual-machines)
- Metasploitable 2 VM : [télécharger ici](https://sourceforge.net/projects/metasploitable/)
- 8 GB RAM minimum recommandé

### Installation
```bash
# 1. Cloner le repo
git clone https://github.com/moez-og/security-audit-lab.git
cd security-audit-lab

# 2. Configurer le réseau interne sur VirtualBox
#    → Les deux VMs sur le même "Host-Only Network" (192.168.56.0/24)

# 3. Lancer le script de setup
chmod +x scripts/setup_lab.sh
./scripts/setup_lab.sh

# 4. Lancer le scan automatisé
python3 scripts/auto_scan.py --target 192.168.56.10
```

---

## 📊 Vulnérabilités Identifiées (Résumé)

| # | Vulnérabilité | CVE | Sévérité | Service | Statut |
|---|---|---|---|---|---|
| 1 | vsftpd 2.3.4 Backdoor | CVE-2011-2523 | 🔴 Critical | FTP (21) | Documenté |
| 2 | Samba MS-RPC Shell | CVE-2007-2447 | 🔴 Critical | SMB (445) | Documenté |
| 3 | OpenSSH Username Enum | CVE-2018-15473 | 🟡 Medium | SSH (22) | Documenté |
| 4 | Apache HTTP Server Info | CVE-2003-1418 | 🟠 High | HTTP (80) | Documenté |
| 5 | MySQL Anonymous Login | - | 🟠 High | MySQL (3306) | Documenté |

> ⚠️ **Disclaimer** : Toutes les opérations ont été effectuées dans un environnement **isolé et fermé**. Aucune machine réelle n'a été ciblée. Ce projet est à des fins **éducatives uniquement**.

---

## 📄 Rapport d'Audit

Le rapport complet est disponible ici : [`reports/audit_report.md`](reports/audit_report.md)

Il contient :
- Executive Summary
- Méthodologie utilisée
- Détail de chaque vulnérabilité + preuve (PoC)
- Plan de remédiation et patch management
- Recommandations de sécurité

---

## 🔧 Scripts

### `auto_scan.py`
Automatise la chaîne complète : scan Nmap → parsing → rapport JSON.
```bash
python3 scripts/auto_scan.py --target 192.168.56.10 --output reports/
```

### `vuln_parser.py`
Parse les fichiers de sortie Nmap/Nikto et génère un résumé structuré.
```bash
python3 scripts/vuln_parser.py --input reports/nmap_full_scan.txt
```

---

## 📚 Références

- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [NIST NVD – CVE Database](https://nvd.nist.gov/)
- [Kali Linux Tools](https://www.kali.org/tools/)
- [Metasploitable 2 Walkthrough](https://docs.rapid7.com/metasploit/metasploitable-2/)

---

## 👤 Auteur

**Moez Ouaghrem**  
Étudiant Ingénieur – Esprit, Tunis  
🔗 [LinkedIn](https://www.linkedin.com/in/moez-ouaghrem/) | [GitHub](https://github.com/moez-og)
