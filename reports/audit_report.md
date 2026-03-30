# Rapport d'Audit de Sécurité – Metasploitable 2

**Auditeur :** Moez Ouaghrem  
**Date :** 2025  
**Environnement :** Lab virtuel isolé (VirtualBox)  
**Cible :** Metasploitable 2 – 192.168.56.10  
**Auditeur :** Kali Linux – 192.168.56.1  

---

## 1. Executive Summary

Cet audit a été réalisé dans le cadre d'un projet personnel visant à reproduire les étapes d'un audit de sécurité professionnel en environnement virtuel contrôlé.

La machine cible (Metasploitable 2) présente **5 vulnérabilités critiques ou élevées**, dont plusieurs permettraient à un attaquant d'obtenir un accès complet au système. Ces vulnérabilités sont principalement dues à des versions de logiciels obsolètes et à des configurations par défaut non sécurisées.

**Niveau de risque global : 🔴 CRITIQUE**

---

## 2. Méthodologie

L'audit suit la méthodologie **OWASP Testing Guide** et se déroule en 5 phases :

| Phase | Description | Outils |
|---|---|---|
| 1. Reconnaissance | Découverte des hôtes et services | Nmap |
| 2. Scan de vulnérabilités | Identification des failles | Nmap scripts, Nikto |
| 3. Analyse | Classification et scoring CVSS | Manuel + NVD |
| 4. Documentation | Rédaction des preuves (PoC) | Screenshots |
| 5. Remédiation | Plan de correctifs | Manuel |

---

## 3. Résultats du Scan

### 3.1 Ports et Services Détectés

```
PORT     STATE  SERVICE      VERSION
21/tcp   open   ftp          vsftpd 2.3.4
22/tcp   open   ssh          OpenSSH 4.7p1
80/tcp   open   http         Apache httpd 2.2.8
139/tcp  open   netbios-ssn  Samba 3.x
445/tcp  open   microsoft-ds Samba 3.0.20
3306/tcp open   mysql        MySQL 5.0.51a
```

---

## 4. Vulnérabilités Identifiées

### VUL-001 – vsftpd 2.3.4 Backdoor
- **CVE :** CVE-2011-2523
- **Sévérité :** 🔴 CRITIQUE (CVSS 10.0)
- **Service :** FTP – Port 21
- **Description :** La version vsftpd 2.3.4 contient une backdoor intentionnelle introduite dans le code source. Une connexion avec un username contenant `:)` ouvre un shell root sur le port 6200.
- **Impact :** Accès root complet au système
- **Remédiation :** Mettre à jour vsftpd vers la version 3.0.5+. Désactiver FTP si non nécessaire, utiliser SFTP.

---

### VUL-002 – Samba MS-RPC Shell Command Injection
- **CVE :** CVE-2007-2447
- **Sévérité :** 🔴 CRITIQUE (CVSS 9.3)
- **Service :** SMB – Port 445
- **Description :** La version Samba 3.0.20 permet l'injection de commandes via le paramètre username lors de l'authentification MS-RPC.
- **Impact :** Exécution de commandes arbitraires à distance
- **Remédiation :** Mettre à jour Samba vers la version 4.x. Restreindre l'accès SMB via firewall.

---

### VUL-003 – Apache HTTP Server Information Disclosure
- **CVE :** CVE-2003-1418
- **Sévérité :** 🟠 ÉLEVÉE (CVSS 7.5)
- **Service :** HTTP – Port 80
- **Description :** Le serveur Apache 2.2.8 expose des informations sensibles (version, OS) dans les headers HTTP et les pages d'erreur.
- **Impact :** Facilite les attaques ciblées
- **Remédiation :** Ajouter `ServerTokens Prod` et `ServerSignature Off` dans httpd.conf. Mettre à jour Apache.

---

### VUL-004 – OpenSSH Username Enumeration
- **CVE :** CVE-2018-15473
- **Sévérité :** 🟡 MOYENNE (CVSS 5.3)
- **Service :** SSH – Port 22
- **Description :** OpenSSH 4.7p1 permet d'énumérer les noms d'utilisateurs valides via des différences de timing dans les réponses.
- **Impact :** Facilite les attaques par brute force
- **Remédiation :** Mettre à jour OpenSSH vers 8.x+. Implémenter fail2ban. Utiliser l'authentification par clé.

---

### VUL-005 – MySQL Anonymous Login
- **Sévérité :** 🟠 ÉLEVÉE
- **Service :** MySQL – Port 3306
- **Description :** Le serveur MySQL accepte des connexions anonymes sans mot de passe depuis le réseau local.
- **Impact :** Accès non autorisé aux bases de données
- **Remédiation :** Supprimer les comptes anonymes (`DELETE FROM mysql.user WHERE User=''`). Restreindre l'accès MySQL au localhost uniquement.

---

## 5. Plan de Remédiation (Patch Management)

| Priorité | Vulnérabilité | Action | Délai |
|---|---|---|---|
| 🔴 P1 | vsftpd Backdoor | Désinstaller / mettre à jour | Immédiat |
| 🔴 P1 | Samba RCE | Mettre à jour + firewall | Immédiat |
| 🟠 P2 | MySQL Anonymous | Supprimer comptes anonymes | 48h |
| 🟠 P2 | Apache Info Disclosure | Config ServerTokens | 48h |
| 🟡 P3 | OpenSSH Enum | Mise à jour + fail2ban | 1 semaine |

---

## 6. Recommandations Générales

1. **Mises à jour régulières** : Appliquer les patches de sécurité dès leur disponibilité
2. **Principe du moindre privilège** : Chaque service doit tourner avec les droits minimaux
3. **Segmentation réseau** : Isoler les services critiques (VLAN)
4. **Pare-feu** : Fermer tous les ports non nécessaires
5. **Monitoring** : Mettre en place des logs centralisés et des alertes (SIEM)
6. **Authentification forte** : Remplacer les mots de passe par des clés SSH

---

## 7. Conclusion

Cet audit démontre qu'un système non maintenu présente des risques critiques exploitables en quelques minutes. La mise en place d'une politique de patch management rigoureuse et d'une surveillance continue est indispensable pour sécuriser toute infrastructure.

---

*Rapport rédigé dans un cadre éducatif. Toutes les opérations ont été effectuées dans un environnement virtuel isolé.*
