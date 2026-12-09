"""SessionStart : si .session-design est resté à la racine, les dossiers de design sont déverrouillés.

Avertit l'utilisateur (systemMessage) et l'agent (additionalContext) : dans une session normale, le fichier
doit être supprimé ; dans une session de design, l'agent le supprime lui-même à la fin, une fois la suite de
tests verte et le commit fait (BRIEF-SESSION-DESIGN.md, section 0). Ne bloque jamais le démarrage.
"""

from __future__ import annotations

import json
import subprocess
import sys

from _commun import RACINE, lire_entree

MESSAGE = (".session-design est présent à la racine du dépôt : gabarits/, bibliotheque/, charte/, design/ et "
           "tests/reference/ sont déverrouillés. Si cette session n'est pas une session de design, supprimez-le.")
CONSIGNE = (MESSAGE + " Agent : demande à l'utilisateur si c'est une session de design avant toute écriture dans "
            "ces dossiers ; si oui, supprime .session-design toi-même à la fin, après la suite verte et le commit.")


# GitHub fait foi pour l'admin et la tournée : elles lisent le dépôt theta-kit (le dossier parent), pas un dépôt
# serie-ml/.git imbriqué. Le 14 novembre, le Nº 04 refait depuis serie-ml/ a été commité dans ce dépôt intérieur,
# jamais dans theta-kit : validation refusée trois fois dans l'admin, puis 6 posts en retard.
SUIVIS = ("etat.yaml", "calendrier.yaml", "contenu", "sortie", "publier", "sources", "banque", "serie")
DEPOT = RACINE.parent if (RACINE.parent / ".git").exists() else RACINE


def _git(*args: str) -> str | None:
    try:
        r = subprocess.run(["git", "-C", str(DEPOT), *args], capture_output=True, text=True, encoding="utf-8", timeout=15)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


def travail_non_envoye() -> str | None:
    """Ce que GitHub (theta-kit) n'a pas : fichiers de production sans commit, commits pas poussés, dépôt imbriqué."""
    prefixe = "" if DEPOT == RACINE else f"{RACINE.name}/"
    modifies = [l for l in (_git("status", "--porcelain", "--", *(prefixe + s for s in SUIVIS)) or "").splitlines() if l.strip()]
    # « # branch.ab +2 -6 » : 2 commits locaux pas poussés (pas de @{u} : Git pour Windows le déforme hors shell).
    en_avance = "0"
    for ligne in (_git("status", "--porcelain=v2", "--branch", "--untracked-files=no", "--", prefixe + "etat.yaml") or "").splitlines():
        if ligne.startswith("# branch.ab "):
            en_avance = ligne.split()[2].lstrip("+")
    morceaux = []
    if DEPOT != RACINE and (RACINE / ".git").exists():
        morceaux.append("serie-ml/.git existe encore : un commit fait depuis serie-ml/ n'atteint pas theta-kit")
    if modifies:
        morceaux.append(f"{len(modifies)} fichier(s) de production modifié(s) sans commit dans {DEPOT.name}")
    if en_avance not in ("", "0"):
        morceaux.append(f"{en_avance} commit(s) de {DEPOT.name} pas poussé(s)")
    if not morceaux:
        return None
    return ("Travail que GitHub n'a pas : " + " ; ".join(morceaux) + ". L'admin et la tournée LinkedIn lisent "
            f"{DEPOT.name} sur GitHub : tant que ce n'est pas poussé, la validation y est refusée et rien ne part.")


def main() -> None:
    lire_entree()
    messages, consignes = [], []
    if (RACINE / ".session-design").exists():
        messages.append(MESSAGE)
        consignes.append(CONSIGNE)
    attente = travail_non_envoye()
    if attente:
        messages.append(attente)
        consignes.append(attente + " Agent : signale-le à l'utilisateur dès ta première réponse ; à la fin de toute "
                         "production d'épisode, propose le commit et le push.")
    if not messages:
        return
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps({"systemMessage": " ".join(messages),
                      "hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": " ".join(consignes)}},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
    sys.exit(0)
