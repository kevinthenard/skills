#!/usr/bin/env python3
"""Génère les références du skill accessibilite-rgaa à partir du criteres.json officiel du RGAA.

Produit, dans le dossier de sortie :
  - criteres.md          liste des critères, avec la correspondance WCAG
  - tests.md             tests unitaires de chaque critère
  - grille-audit.csv     grille d'audit vierge (une ligne par critère)

Usage :
  python3 scripts/generer_references.py --source criteres.json --version 4.1.2 --out references
  python3 scripts/generer_references.py --source https://raw.githubusercontent.com/.../criteres.json \
         --version 5.0 --out references

Source de la version 4.1.2 :
  https://raw.githubusercontent.com/DISIC/accessibilite.numerique.gouv.fr/main/RGAA/criteres.json
Pour une version ultérieure (RGAA 5), prendre le fichier publié par la DINUM
(https://accessibilite.numerique.gouv.fr). Si la structure du JSON a changé, le script s'arrête
avec un message explicite : adapter alors la fonction `lire_themes`, ne jamais compléter à la main.

Les données du RGAA sont publiées sous Licence ouverte Etalab 2.0.
"""
import argparse
import csv
import json
import re
import sys
import urllib.request
from pathlib import Path


def charger(source: str) -> dict:
    if re.match(r"^https?://", source):
        with urllib.request.urlopen(source, timeout=30) as reponse:
            return json.load(reponse)
    return json.loads(Path(source).read_text(encoding="utf-8"))


def lire_themes(donnees: dict) -> list:
    """Structure attendue (RGAA 4.x) : {"topics": [{"topic", "number", "criteria": [{"criterium": {...}}]}]}."""
    if not isinstance(donnees, dict) or "topics" not in donnees:
        sys.exit("Structure inattendue : clé 'topics' absente. Adapter lire_themes() à la nouvelle version.")
    themes = []
    for theme in donnees["topics"]:
        try:
            criteres = []
            for entree in theme["criteria"]:
                critere = entree["criterium"]
                criteres.append(
                    {
                        "numero": f"{theme['number']}.{critere['number']}",
                        "titre": nettoyer(critere["title"]),
                        "tests": critere["tests"],
                        "wcag": [
                            w
                            for ref in critere.get("references", [])
                            for w in ref.get("wcag", [])
                        ],
                    }
                )
            themes.append({"numero": theme["number"], "nom": theme["topic"], "criteres": criteres})
        except KeyError as erreur:
            sys.exit(f"Structure inattendue : clé {erreur} absente. Adapter lire_themes() à la nouvelle version.")
    return themes


def nettoyer(texte: str) -> str:
    """Retire les liens de glossaire `[mot](#ancre)` en gardant le mot."""
    return re.sub(r"\[([^\]]+)\]\(#[^)]+\)", r"\1", texte).strip()


def ecrire_criteres(themes, version, sortie: Path) -> int:
    total = sum(len(t["criteres"]) for t in themes)
    lignes = [
        f"# Critères RGAA {version} — {total} critères, {len(themes)} thématiques",
        "",
        f"Source : RGAA {version}, DINUM (https://accessibilite.numerique.gouv.fr), Licence ouverte Etalab 2.0. "
        "Chaque critère renvoie aux critères de succès WCAG correspondants (niveau entre parenthèses).",
        "",
        "Un critère est **conforme** si tous ses tests sont validés, **non conforme** si l'un échoue, "
        "**non applicable** si le contenu concerné n'existe pas. Le détail des tests unitaires est dans `tests.md`.",
        "",
    ]
    for theme in themes:
        lignes += [f"## {theme['numero']}. {theme['nom']} ({len(theme['criteres'])} critères)", ""]
        for c in theme["criteres"]:
            wcag = f" _(WCAG : {' ; '.join(c['wcag'])})_" if c["wcag"] else ""
            lignes.append(f"- **{c['numero']}** — {c['titre']}{wcag}")
        lignes.append("")
    (sortie / "criteres.md").write_text("\n".join(lignes), encoding="utf-8")
    return total


def ecrire_tests(themes, version, sortie: Path) -> int:
    nombre = 0
    lignes = [
        "TITRE",
        "",
        f"Source : RGAA {version}, DINUM, Licence ouverte Etalab 2.0. Numérotation `thématique.critère.test`. "
        "Les lignes en retrait sont les conditions à vérifier pour le test.",
        "",
    ]
    for theme in themes:
        lignes += [f"## {theme['numero']}. {theme['nom']}", ""]
        for c in theme["criteres"]:
            lignes += [f"### Critère {c['numero']}", c["titre"], ""]
            for cle, valeur in c["tests"].items():
                nombre += 1
                lignes.append(f"- **{c['numero']}.{cle}** — {nettoyer(valeur[0])}")
                for sous in valeur[1:]:
                    lignes.append(f"  - {nettoyer(sous)}")
            lignes.append("")
    lignes[0] = f"# Tests unitaires RGAA {version} — {nombre} tests"
    (sortie / "tests.md").write_text("\n".join(lignes), encoding="utf-8")
    return nombre


def ecrire_grille(themes, version, sortie: Path) -> None:
    colonnes = [
        "critere", "theme", "intitule", "wcag", "statut (C/NC/NA)", "page ou composant",
        "constat", "bloquant (oui/non)", "correctif propose", "ecart WCAG 2.2 (oui/non)", "commentaire",
    ]
    with (sortie / "grille-audit.csv").open("w", newline="", encoding="utf-8") as fichier:
        ecrivain = csv.writer(fichier, delimiter=";")
        ecrivain.writerow(colonnes)
        for theme in themes:
            for c in theme["criteres"]:
                ecrivain.writerow([c["numero"], theme["nom"], c["titre"], " ; ".join(c["wcag"]),
                                   "", "", "", "", "", "", ""])


def main() -> None:
    analyse = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    analyse.add_argument("--source", required=True, help="chemin ou URL du criteres.json")
    analyse.add_argument("--version", required=True, help="version du RGAA, par exemple 4.1.2")
    analyse.add_argument("--out", default="references", help="dossier de sortie")
    arguments = analyse.parse_args()

    sortie = Path(arguments.out)
    sortie.mkdir(parents=True, exist_ok=True)
    themes = lire_themes(charger(arguments.source))
    total = ecrire_criteres(themes, arguments.version, sortie)
    tests = ecrire_tests(themes, arguments.version, sortie)
    ecrire_grille(themes, arguments.version, sortie)
    print(f"RGAA {arguments.version} : {len(themes)} thématiques, {total} critères, {tests} tests -> {sortie}/")


if __name__ == "__main__":
    main()
