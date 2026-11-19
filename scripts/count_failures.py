"""Compte les échecs SSH par IP source (script utilisé par l'agent en Mission 1).
Usage : python scripts/count_failures.py data/auth.log
"""
import re
import sys
from collections import Counter

compteur = Counter()
motif = re.compile(r"Failed password for (?:invalid user )?\S+ from (\S+)")

with open(sys.argv[1]) as f:
    for ligne in f:
        m = motif.search(ligne)
        if m:
            compteur[m.group(1)] += 1

print(compteur.most_common())
