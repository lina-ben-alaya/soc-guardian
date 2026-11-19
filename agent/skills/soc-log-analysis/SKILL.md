---
name: soc-log-analysis
description: Analyser un fichier auth.log ou syslog Linux pour détecter brute-force, attaques par dictionnaire et compromissions SSH, puis produire un rapport d'incident. Utiliser dès qu'un fichier de logs est fourni.
---

# Compétence : Analyse de logs SSH

## Étapes
1. Charger le fichier avec Python et extraire les lignes `Failed password`, `Accepted password`, `invalid user`, `sudo`.
2. Compter les échecs par IP source (regex : `from (\d+\.\d+\.\d+\.\d+)`).
3. Détecter :
   - Brute-force : ≥ 5 échecs depuis la même IP → MITRE T1110.001
   - Dictionnaire : ≥ 10 « invalid user » différents → MITRE T1110.003
   - Compromission : échecs PUIS « Accepted » depuis la même IP → MITRE T1078 (Valid Accounts), CRITIQUE
   - Commande sensible (ex. /etc/shadow) après connexion suspecte → MITRE T1003.008, CRITIQUE
4. Vérifier chaque IP par rapport à la politique (réseaux autorisés 10.0.0.0/24).
5. Produire le rapport au format : INC-AAAAMMJJ-NN, date, serveur, IP, type, MITRE, gravité, preuves, actions.

## Code de référence
```python
import re, collections
fails = collections.Counter()
for l in open("auth.log"):
    if "Failed password" in l:
        fails[re.search(r"from (\S+)", l).group(1)] += 1
print(fails.most_common())
```
