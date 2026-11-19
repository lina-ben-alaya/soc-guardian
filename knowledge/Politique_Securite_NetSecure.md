---
title: "Politique de Sécurité SSH et Réponse aux Incidents"
subtitle: "Entreprise fictive NetSecure Nabeul — Document interne v1.0"
---

# 1. Objet
Ce document définit les règles d'accès SSH aux serveurs et la conduite à tenir par l'équipe SOC en cas d'incident.

# 2. Règles d'accès SSH
- R1 : La connexion SSH directe avec le compte **root** est interdite.
- R2 : Seuls les réseaux internes **10.0.0.0/24** (administration) sont autorisés à se connecter en SSH.
- R3 : Le réseau **192.168.1.0/24** (bureautique) n'a PAS le droit d'accéder aux serveurs en SSH.
- R4 : L'authentification par clé est recommandée ; les mots de passe doivent faire au moins 12 caractères.
- R5 : La lecture du fichier /etc/shadow est réservée aux administrateurs système, uniquement sur ticket.

# 3. Seuils de détection
| Événement | Seuil | Classification |
|---|---|---|
| Échecs de connexion depuis une même IP | ≥ 5 en 5 min | Brute-force — Gravité MOYENNE |
| Échecs sur utilisateurs inexistants (invalid user) | ≥ 10 | Attaque par dictionnaire — Gravité MOYENNE |
| Échecs suivis d'une connexion réussie | 1 occurrence | Compromission probable — Gravité CRITIQUE |
| Commande sensible après connexion suspecte | 1 occurrence | Gravité CRITIQUE |

# 4. Actions de réponse
- Gravité FAIBLE : surveillance, aucune action.
- Gravité MOYENNE : blocage de l'IP sur le pare-feu (iptables / fail2ban) pendant 24 h, signalement au responsable réseau.
- Gravité CRITIQUE : blocage immédiat de l'IP, désactivation du compte concerné, réinitialisation du mot de passe, isolement du serveur, escalade au RSSI sous 15 minutes.

# 5. Format du rapport d'incident
Tout rapport doit contenir : identifiant de l'incident (INC-AAAAMMJJ-NN), date, serveur concerné, IP source, type d'attaque, référence MITRE ATT&CK, gravité, preuves (extraits de logs), actions recommandées.

# 6. Contacts
- Équipe réseau : reseau@netsecure.tn
- RSSI : rssi@netsecure.tn
