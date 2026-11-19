# 🛡️ SOC-Guardian

**Un agent IA « SOC Analyst Junior » qui détecte les attaques SSH et prépare la réponse aux incidents.**

> Examen pratique — Module *Architectures d'IA Avancées et Automatisation*
> **Lina Ben Alaya** · RSI31 · ISET Nabeul · Novembre 2026

SOC-Guardian joue le rôle d'un analyste SOC de niveau 1 pour l'entreprise fictive **NetSecure Nabeul**.
À partir d'un journal `auth.log` brut, il :

1. **détecte** les attaques SSH (brute-force, dictionnaire, compromission) ;
2. les **classe** selon la politique de sécurité de l'entreprise et le référentiel **MITRE ATT&CK** ;
3. **génère** les contre-mesures réseau (**iptables**, **fail2ban**) ;
4. **rédige** le rapport d'incident et **prépare** les e-mails d'alerte.

Trois exigences guident sa conception : **fiable** (aucune donnée inventée), **conforme** (applique la politique) et **contrôlé** (aucune action sans validation humaine).

---

## 📊 Résultats

| Indicateur | Résultat |
|---|---|
| IP malveillantes détectées | **3 / 3** |
| Faux positifs signalés | **0** |
| Comptages exacts (Python) | **100 %** |
| Actions exécutées sans validation | **0** |

![Mission 1 — résultat](docs/captures/mission1_resultat.png)

---

## 🏗️ Architecture

![Architecture de SOC-Guardian](docs/architecture.png)

| # | Fonctionnalité | Mise en œuvre |
|---|---|---|
| 1 | **Instructions** | [`agent/system_prompt.txt`](agent/system_prompt.txt) : rôle, 7 règles, format de sortie |
| 2 | **Skill** | [`agent/skills/soc-log-analysis/SKILL.md`](agent/skills/soc-log-analysis/SKILL.md) : regex, seuils, MITRE |
| 3 | **Outil** | Exécution de code Python ([`scripts/count_failures.py`](scripts/count_failures.py)) |
| 4 | **Connecteur** | Gmail : création de brouillons d'alerte |
| 5 | **Plugins** | Recherche web (réputation des IP), deep-research, Claude Docs |
| 6 | **MCP** | Serveur `server-filesystem` « soc-logs » ([`mcp/claude_desktop_config.json`](mcp/claude_desktop_config.json)) |
| 7 | **Connaissances** | [Politique de Sécurité NetSecure](knowledge/Politique_Securite_NetSecure.md) (RAG) |
| 8 | **Mémoire** | Court terme (contexte du fil) + long terme (préférences) |
| 9 | **Authentification** | OAuth2 (Gmail), autorisation explicite des outils MCP, Microsoft Entra ID |

---

## 📁 Structure du dépôt

```
soc-guardian/
├── agent/
│   ├── system_prompt.txt              # Instructions de l'agent
│   └── skills/soc-log-analysis/       # Skill d'analyse de logs (SKILL.md)
├── knowledge/                         # Politique de sécurité (base de connaissances)
├── mcp/claude_desktop_config.json     # Configuration du serveur MCP local
├── data/auth.log                      # Journal de test (107 lignes)
├── scripts/
│   ├── generate_auth_log.py           # Régénère auth.log (graine fixe)
│   └── count_failures.py              # Comptage des échecs par IP
├── missions/README.md                 # Les 3 missions : prompts et résultats
├── copilot/SOC-Helper_instructions.md # Partie 2 : agent Microsoft 365
└── docs/
    ├── architecture.png / architecture.dot
    └── captures/
```

---

## 🚀 Reproduire le projet

### 1. Données de test
```bash
python scripts/generate_auth_log.py data/auth.log   # 107 lignes, résultat identique
python scripts/count_failures.py data/auth.log
# [('185.220.101.45', 45), ('45.155.205.233', 28), ('192.168.1.50', 18), ('10.0.0.15', 1), ('10.0.0.22', 1)]
```

### 2. Agent Claude
1. Créer un projet **SOC-Guardian** sur claude.ai.
2. Coller [`agent/system_prompt.txt`](agent/system_prompt.txt) dans les **instructions du projet**.
3. Ajouter [`knowledge/Politique_Securite_NetSecure.pdf`](knowledge/Politique_Securite_NetSecure.pdf) aux **fichiers du projet**.
4. Zipper le dossier `agent/skills/soc-log-analysis` et l'importer dans **Personnaliser → Skills**.
5. Activer l'**exécution de code**, la **recherche web** et le connecteur **Gmail**.

### 3. Serveur MCP (Claude Desktop, Windows)
1. Installer **Node.js** LTS.
2. Copier `data/auth.log` dans `C:\SOC-Guardian\Logs\`.
3. Coller [`mcp/claude_desktop_config.json`](mcp/claude_desktop_config.json) via **Paramètres → Développeur → Modifier la config**.
4. Quitter complètement puis relancer Claude Desktop.

![MCP — lecture du journal](docs/captures/mcp_lecture_auth_log.png)

### 4. Lancer les missions
Les prompts exacts et les résultats attendus sont dans [`missions/README.md`](missions/README.md).

---

## 🤝 Partie 2 : Microsoft Agent-a-Thon

**SOC-Helper**, un second agent créé avec **Agent Builder** (Microsoft 365 Copilot), répond aux employés sur la politique SSH. Il a été testé sur le web et dans **Microsoft Teams**.
La version Copilot Studio (outil Work IQ + politique sur OneDrive) a été bloquée par une restriction de licence du compte étudiant.
👉 [`copilot/SOC-Helper_instructions.md`](copilot/SOC-Helper_instructions.md)

---

## ⚠️ Limites connues

- **MCP local et agent cloud** : le serveur MCP fonctionne dans Claude Desktop, mais n'est pas accessible au projet cloud. Les missions ont donc utilisé le fichier en pièce jointe.
- **Pas de vrai RAG côté Microsoft** : faute de licence, la politique est intégrée aux instructions de SOC-Helper.
- **Données simulées** : `auth.log` est un jeu de test créé pour le projet, et non des logs réels.
- **Évaluation limitée** : 3 missions sur un seul fichier, sans mesure de précision ni de rappel.
- **Réputation des IP** : AbuseIPDB et GreyNoise n'étaient pas accessibles pendant les tests.

## 🔭 Améliorations prévues

- Serveur MCP distant (HTTP + OAuth) accessible à l'agent cloud
- Clé API AbuseIPDB / VirusTotal pour la réputation des IP
- Jeu d'évaluation sur logs réels anonymisés (précision / rappel)
- Intégration SIEM (Wazuh, Microsoft Sentinel) et ServiceNow

---

## 📄 Documentation

Le document technique complet et la présentation de soutenance ont été remis séparément à l'enseignant et au jury.

> *NetSecure Nabeul, ses adresses e-mail et ses adresses IP internes sont fictives et ont été créées pour ce projet pédagogique.*
