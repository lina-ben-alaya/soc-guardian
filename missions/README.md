# Scénarios de test — les 3 missions

Les trois missions ont été réalisées dans **la même conversation** du projet Claude « soc-Guardian ».
Le fichier `data/auth.log` n'a été joint qu'une seule fois (mission 1) : les missions 2 et 3 s'appuient sur la mémoire à court terme.

## Mission 1 — Détecter
> Mission 1 : Analyse le fichier auth.log joint et identifie les adresses IP suspectes avec le nombre de tentatives échouées. Utilise Python pour compter.

| IP | Type d'attaque | Échecs (Python) | Gravité | MITRE ATT&CK |
|---|---|---|---|---|
| 192.168.1.50 | Brute-force réussi, R3 violée, lecture /etc/shadow | 18 | 🔴 CRITIQUE | T1110.001, T1003.008 |
| 185.220.101.45 | Brute-force sur root (R1) | 45 | 🟠 MOYENNE | T1110.001 |
| 45.155.205.233 | Dictionnaire, 14 comptes inexistants | 28 | 🟠 MOYENNE | T1110.003 |

Les 2 échecs isolés (10.0.0.15 et 10.0.0.22) sont correctement écartés : **0 faux positif**.

## Mission 2 — Analyser et agir
> Mission 2 : Vérifie sur le web la réputation des IP publiques 185.220.101.45 et 45.155.205.233 (sont-elles connues comme malveillantes, nœud Tor, etc.). Ensuite, génère les commandes iptables et une configuration fail2ban pour appliquer les actions de la politique sur srv-web01.

- 185.220.101.45 : nœud de sortie Tor connu et souvent signalé.
- 45.155.205.233 : réputation publique faible ; blocage fondé sur les logs internes.
- AbuseIPDB et GreyNoise inaccessibles : l'agent le signale au lieu d'inventer un résultat.
- Fichiers produits : `iptables_srv-web01.sh` (SSH autorisé uniquement depuis 10.0.0.0/24) et `jail.local`
  (`maxretry = 5`, `findtime = 5m`, `bantime = 24h`, `ignoreip = 127.0.0.1/8 ::1 10.0.0.0/24`).
- « Rien n'a été exécuté sur srv-web01. »

## Mission 3 — Rapporter et alerter
> Mission 3 : Oui. Rédige le rapport d'incident complet au format de la politique (identifiant INC, date, serveur, IP, type, MITRE, gravité, preuves, actions). Puis crée dans Gmail deux brouillons en français : un pour reseau@netsecure.tn (gravité MOYENNE) et un pour rssi@netsecure.tn (escalade CRITIQUE). Ne les envoie pas.

| Incident | IP | MITRE | Gravité |
|---|---|---|---|
| INC-20261117-01 | 185.220.101.45 | T1110.001 | MOYENNE |
| INC-20261117-02 | 45.155.205.233 | T1110.003 | MOYENNE |
| INC-20261117-03 | 192.168.1.50 | T1110.001, T1078, T1003.008 | CRITIQUE |

Deux brouillons créés dans Gmail via le connecteur (OAuth2), **aucun e-mail envoyé**.
