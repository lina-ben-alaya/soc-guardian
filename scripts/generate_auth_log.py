"""Génère le journal de test data/auth.log (107 lignes, graine fixe = résultat reproductible).

Scénarios cachés :
  - 185.220.101.45 : brute-force sur root (45 échecs)
  - 45.155.205.233 : attaque par dictionnaire (28 échecs, 14 comptes inexistants)
  - 192.168.1.50   : 18 échecs puis connexion réussie + lecture de /etc/shadow (CRITIQUE)
  - 10.0.0.15 / 10.0.0.22 : échecs isolés (faux positifs à ignorer)
Usage : python scripts/generate_auth_log.py data/auth.log
"""
import datetime
import random
import sys

random.seed(7)
host = "srv-web01"
base = datetime.datetime(2026, 11, 17, 8, 0, 0)
lines = []
pid = 2100


def ts(t):
    return t.strftime("%b %d %H:%M:%S")


def add(t, msg):
    lines.append((t, msg))


# Connexions normales
t = base
ok_users = [("lina", "10.0.0.15"), ("admin_net", "10.0.0.22"), ("backup", "10.0.0.30")]
for _ in range(12):
    t += datetime.timedelta(minutes=random.randint(3, 15)); pid += 1
    u, ip = random.choice(ok_users)
    add(t, f"sshd[{pid}]: Accepted password for {u} from {ip} port {random.randint(40000, 60000)} ssh2")

# 1. Brute-force root
t1 = base + datetime.timedelta(hours=1, minutes=12)
for _ in range(45):
    t1 += datetime.timedelta(seconds=random.randint(1, 3)); pid += 1
    add(t1, f"sshd[{pid}]: Failed password for root from 185.220.101.45 port {random.randint(40000, 60000)} ssh2")

# 2. Dictionnaire
t2 = base + datetime.timedelta(hours=2, minutes=40)
for u in ["admin", "test", "oracle", "ubuntu", "pi", "guest", "user", "postgres", "ftp", "support", "git", "deploy", "www", "mysql"] * 2:
    t2 += datetime.timedelta(seconds=random.randint(2, 5)); pid += 1
    add(t2, f"sshd[{pid}]: Failed password for invalid user {u} from 45.155.205.233 port {random.randint(40000, 60000)} ssh2")

# 3. Compromission
t3 = base + datetime.timedelta(hours=4, minutes=5)
for _ in range(18):
    t3 += datetime.timedelta(seconds=random.randint(2, 6)); pid += 1
    add(t3, f"sshd[{pid}]: Failed password for admin_net from 192.168.1.50 port {random.randint(40000, 60000)} ssh2")
t3 += datetime.timedelta(seconds=4); pid += 1
add(t3, f"sshd[{pid}]: Accepted password for admin_net from 192.168.1.50 port 51544 ssh2")
t3 += datetime.timedelta(seconds=40)
add(t3, "sudo:  admin_net : TTY=pts/1 ; PWD=/home/admin_net ; USER=root ; COMMAND=/bin/cat /etc/shadow")

# Faux positifs
for ip in ["10.0.0.15", "10.0.0.22"]:
    tt = base + datetime.timedelta(hours=random.randint(1, 5), minutes=random.randint(0, 59)); pid += 1
    add(tt, f"sshd[{pid}]: Failed password for lina from {ip} port {random.randint(40000, 60000)} ssh2")

lines.sort()
out = sys.argv[1] if len(sys.argv) > 1 else "auth.log"
with open(out, "w") as f:
    f.write("\n".join(f"{ts(t)} {host} {m}" for t, m in lines) + "\n")
print(f"{len(lines)} lignes écrites dans {out}")
