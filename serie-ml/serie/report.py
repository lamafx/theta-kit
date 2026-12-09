"""serie reporter : déplacer la date d'un seul post (épisode ou bilan), décidé par l'auteur (admin, A10).
serie recaler : après un retard, faire repartir la série à partir d'un post ; lui et tous les suivants glissent.

Le post garde sa place dans l'ordre de la série : la nouvelle date doit tomber entre celle du post précédent et
celle du suivant, jamais avant une notion qu'il suppose connue. Les autres dates ne bougent pas. Le report est
noté dans calendrier.yaml (`reports`), et publier/NN/date.txt est réécrit ; si l'étape « publication » était à
jour, elle est réenregistrée (seule la date a changé).
"""

from __future__ import annotations

import datetime as dt
import re
from zoneinfo import ZoneInfo

from serie.calendrier import Post, date_en_clair, dates_prevues, posts
from serie.depot import Depot, cle_episode
from serie.etat import charger_calendrier
from serie.reprise import ecrire_atomique, enregistrer_etape, etapes_a_refaire, lire_etat

DELAI_MIN = dt.timedelta(minutes=10)
COMMENTAIRE = "# Reports décidés par l'auteur (serie reporter, admin) : ils remplacent la date calculée."
COMMENTAIRE_REPRISES = ("# Reprises après un retard (serie recaler, admin) : à partir de ce post, la série repart au "
                        "premier créneau de cette date.")


def _post(cle: str) -> tuple[Post, str]:
    if cle.startswith("bilan-"):
        return ("bilan", int(cle.removeprefix("bilan-"))), cle
    return ("episode", int(cle)), cle_episode(cle)


def _ecrire_reports(chemin, reports: dict[str, str], bloc: str = "reports", commentaire: str = COMMENTAIRE) -> None:
    """Réécrit le seul bloc `reports` (ou `reprises`) de calendrier.yaml, sans toucher au reste du fichier."""
    lignes = chemin.read_text(encoding="utf-8").splitlines()
    sortie: list[str] = []
    i = 0
    while i < len(lignes):
        if lignes[i].startswith(f"{bloc}:"):
            if sortie and sortie[-1] == commentaire:
                sortie.pop()
            i += 1
            while i < len(lignes) and lignes[i].startswith((" ", "\t")):
                i += 1
            continue
        sortie.append(lignes[i])
        i += 1
    while sortie and not sortie[-1].strip():
        sortie.pop()
    if reports:
        sortie += [commentaire, f"{bloc}:"] + [f"  '{k}': '{reports[k]}'" for k in sorted(reports)]
    ecrire_atomique(chemin, "\n".join(sortie) + "\n")


def reporter(depot: Depot, cle: str, quand: dt.datetime, maintenant: dt.datetime) -> tuple[dt.datetime, dt.datetime]:
    """Déplace un post ; renvoie (ancienne date, nouvelle date), heures d'Abidjan sans fuseau."""
    calendrier = charger_calendrier(depot)
    zone = ZoneInfo(calendrier.fuseau)
    post, cle = _post(cle)
    quand = quand.replace(tzinfo=None, second=0, microsecond=0)
    dates = dates_prevues(calendrier)
    if post not in dates:
        raise ValueError(f"{cle} : pas de date prévue dans le calendrier")
    brut = lire_etat(depot)
    entree = brut["bilans"][post[1]] if post[0] == "bilan" else brut["episodes"][cle]
    if entree["statut"] in ("publie", "mesure"):
        raise ValueError(f"{cle} : déjà publié, sa date ne bouge plus")
    if quand.replace(tzinfo=zone) < maintenant + DELAI_MIN:
        raise ValueError(f"{cle} : la nouvelle date doit être dans le futur (au moins {DELAI_MIN.seconds // 60} minutes)")
    ordre = [p for saison in posts(calendrier) for p in saison]
    i = ordre.index(post)
    avant = dates.get(ordre[i - 1]) if i > 0 else None
    apres = dates.get(ordre[i + 1]) if i + 1 < len(ordre) else None
    if avant and quand <= avant:
        raise ValueError(f"{cle} : la nouvelle date doit suivre le post précédent ({date_en_clair(avant, calendrier.fuseau)})")
    if apres and quand >= apres:
        raise ValueError(f"{cle} : la nouvelle date doit précéder le post suivant ({date_en_clair(apres, calendrier.fuseau)})")
    ancienne = dates[post]

    # Une date ramenée à celle du calendrier efface le report.
    base = dates_prevues(calendrier.model_copy(update={"reports": {}}))
    reports = {k: v.strftime("%Y-%m-%d %H:%M") for k, v in calendrier.reports.items()}
    if base.get(post) == quand:
        reports.pop(cle, None)
    else:
        reports[cle] = quand.strftime("%Y-%m-%d %H:%M")

    numero = None if post[0] == "bilan" else post[1]
    publication_a_jour = numero is not None and "publication" in brut["episodes"][cle].get("etapes", {}) and not any(
        e == "publication" for e, _ in etapes_a_refaire(depot, numero))
    _ecrire_reports(depot.calendrier, reports)
    fichier_date = depot.racine / "publier" / cle / "date.txt"
    if fichier_date.is_file():
        ecrire_atomique(fichier_date, date_en_clair(quand, calendrier.fuseau) + "\n")
        if publication_a_jour:
            enregistrer_etape(depot, numero, "publication")
    return ancienne, quand


def lire_quand(texte: str) -> dt.datetime:
    """« 2026-11-25 08:30 » ou « 2026-11-25T08:30 »."""
    m = re.fullmatch(r"\s*(\d{4}-\d{2}-\d{2})[ T](\d{1,2}):(\d{2})\s*", texte)
    if not m:
        raise ValueError(f"date « {texte} » : AAAA-MM-JJ HH:MM attendu")
    return dt.datetime.fromisoformat(f"{m[1]}T{int(m[2]):02d}:{m[3]}")


def recaler(depot: Depot, cle: str, le: dt.date, maintenant: dt.datetime) -> dict[str, tuple[dt.datetime, dt.datetime]]:
    """Fait repartir la série à `cle`, au premier créneau à partir du jour `le` ; tous les posts suivants glissent.

    Pour un retard qui s'accumule (Nº 05 à 09, décembre 2026) : `reporter` ne déplace qu'un post entre ses voisins,
    ce qui ne peut pas sortir une file de posts manqués. Renvoie {clé : (ancienne date, nouvelle date)} des posts
    non publiés qui bougent ; leur publier/NN/date.txt est réécrit, et l'étape « publication » réenregistrée si elle
    était à jour (seule la date a changé)."""
    calendrier = charger_calendrier(depot)
    zone = ZoneInfo(calendrier.fuseau)
    post, cle = _post(cle)
    avant = dates_prevues(calendrier)
    if post not in avant:
        raise ValueError(f"{cle} : pas de date prévue dans le calendrier")
    brut = lire_etat(depot)

    def entree(p):
        return brut["bilans"][p[1]] if p[0] == "bilan" else brut["episodes"][cle_episode(p[1])]

    if entree(post)["statut"] in ("publie", "mesure"):
        raise ValueError(f"{cle} : déjà publié, la série reprend après lui")
    if le < maintenant.astimezone(zone).date():
        raise ValueError(f"{cle} : la reprise doit être aujourd'hui ou plus tard")
    ordre = [p for saison in posts(calendrier) for p in saison]
    suivants = ordre[ordre.index(post):]
    genants = sorted(k for k in calendrier.reports if _post(k)[0] in suivants)
    if genants:
        raise ValueError(f"reports à retirer d'abord (ils fixeraient une date hors de la reprise) : {', '.join(genants)}")

    reprises = {k: v.isoformat() for k, v in calendrier.reprises.items()}
    reprises[cle] = le.isoformat()
    nouveau = calendrier.model_copy(update={"reprises": {k: dt.date.fromisoformat(v) for k, v in reprises.items()}})
    apres = dates_prevues(nouveau)
    if apres[post].replace(tzinfo=zone) < maintenant + DELAI_MIN:
        raise ValueError(f"{cle} : le premier créneau trouvé ({date_en_clair(apres[post], calendrier.fuseau)}) est déjà passé ; "
                         "choisissez le jour suivant")

    # Étapes « publication » à jour avant le changement : seule la date bouge, elles le restent.
    a_jour = {p for p in suivants if p[0] == "episode" and "publication" in entree(p).get("etapes", {})
              and (depot.racine / "publier" / cle_episode(p[1]) / "date.txt").is_file()
              and not any(e == "publication" for e, _ in etapes_a_refaire(depot, p[1]))}
    _ecrire_reports(depot.calendrier, reprises, "reprises", COMMENTAIRE_REPRISES)
    bouges = {}
    for p in suivants:
        if entree(p)["statut"] in ("publie", "mesure") or avant.get(p) == apres.get(p):
            continue
        k = f"bilan-{p[1]}" if p[0] == "bilan" else cle_episode(p[1])
        bouges[k] = (avant[p], apres[p])
        fichier_date = depot.racine / "publier" / k / "date.txt"
        if fichier_date.is_file():
            ecrire_atomique(fichier_date, date_en_clair(apres[p], calendrier.fuseau) + "\n")
            if p in a_jour:
                enregistrer_etape(depot, p[1], "publication")
    return bouges
