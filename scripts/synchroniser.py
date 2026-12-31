"""Copie ici les photos nouvelles ou remplacées dans le dépôt Bolidex (Isaac Coffe et Claude).

Provisoire : sert tant que les robots de Bolidex rangent encore leurs photos là-bas.
etat.json garde, pour chaque photo, l'empreinte Git du fichier de Bolidex déjà copié. Une photo n'est copiée que si
cette empreinte a changé. Les robots l'ont déjà mise au bon format : elle est copiée telle quelle.
Ce script ne supprime jamais rien.
"""
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DEPOT = "Isaac-coffe/Bolidex"


def lire(url):
    entetes = {"User-Agent": "Bolidex-photos"}
    if url.startswith("https://api.github.com/") and os.environ.get("GH_TOKEN"):
        entetes["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=entetes), timeout=60) as r:
        return r.read()


def main():
    # Tout est lu sur le même commit, pour ne pas mélanger deux versions.
    commit = json.loads(lire(f"https://api.github.com/repos/{DEPOT}/commits/main"))["sha"]
    arbre = json.loads(lire(f"https://api.github.com/repos/{DEPOT}/git/trees/{commit}?recursive=1"))
    if arbre.get("truncated"):
        raise SystemExit("Liste des fichiers incomplète : on ne touche à rien.")
    fichiers = {f["path"]: f["sha"] for f in arbre["tree"] if f["type"] == "blob"}
    brut = f"https://raw.githubusercontent.com/{DEPOT}/{commit}/"
    cartes = json.loads(lire(brut + "data/cartes.json"))
    etat_f = RACINE / "etat.json"
    etat = json.loads(etat_f.read_text(encoding="utf-8"))
    copiees = 0
    for p in sorted({c["image"] for c in cartes if c.get("image")}):
        if not p.startswith("images/voitures/") or ".." in p or p not in fichiers or etat.get(p) == fichiers[p]:
            continue
        cible = RACINE / "site" / p
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_bytes(lire(brut + urllib.parse.quote(p)))
        etat[p] = fichiers[p]
        copiees += 1
        print("copiée :", p)
    if copiees:
        etat_f.write_text(json.dumps(dict(sorted(etat.items())), indent=0, ensure_ascii=False) + "\n", encoding="utf-8")
    print(copiees, "photo(s) copiée(s).")


if __name__ == "__main__":
    main()
