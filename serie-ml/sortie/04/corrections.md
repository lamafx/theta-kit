# Épisode 04 · corrections automatiques

| Page | Ce qui a échoué | Avant | Après |
| --- | --- | --- | --- |
| 3 (comparaison) | Contrôle : paramètres d'un cas vérifiés contre la forme du visuel (pivot) et non la sienne (decalage) | erreur « paramètres non admis ['fleches'] » | contrôle corrigé (serie/verification.py) : chaque cas avec sa forme |
| 2 (ouverture) | « poids », terme de l'épisode 11 | « poids de la voiture (milliers de livres) » | « masse (milliers de livres) » |
| 4 (définition) | « valeurs », terme de l'épisode 57 | « les valeurs de ses paramètres » ; « valeurs réelles » | « les réglages de ses paramètres » ; « résultats réels » |
| 2 (ouverture) | Prérequis non cité : Nº 01 | « (Nº 02 et 03) » | « (Nº 01, 02 et 03) » |
| 3 (comparaison) | Débordement : « x » rogné par son cadre | cadre 440 × 300 | cadre 440 × 310 |
| 2 (ouverture) | À l'œil : légendes de l'axe et des points qui se chevauchent | domaine [0, 5], plage [0, 36] | domaine [0, 6], plage [0, 42], échelle [126, 8] |

## Mise en conformité de la relecture vérifiée sur le web (2026-10-29)

| Nº | Où | Avant | Après |
| --- | --- | --- | --- |
| C1 | page 2, texte | « Un modèle simple prédit ŷ… » | « La régression linéaire, un modèle simple, prédit ŷ… » (cas particulier dit explicitement) |

## Correction demandée par l'utilisateur (2026-10-30)

Demande : retirer sur toute la série les légendes de commentaire sous les schémas (les légendes et crédits des images réelles restent). Suppression seule, aucune affirmation ajoutée : relecture enregistrée sans nouveau passage du relecteur. La source reste citée en premier commentaire.

| Page | Avant | Après |
| --- | --- | --- |
| 2 (ouverture) | légende « Exemple du cours Machine Learning de Google. » | pas de légende (vide au-dessus du pied : 222 px, seuil 287) |

## Réécriture demandée par l'utilisateur (2026-10-30) : fil de la saison

Demande : appliquer toutes les pistes de la critique du 2026-10-30 (exemple suivi, mêmes mots d'un épisode à l'autre, une seule nuance par épisode, question de la page précédente rendue visible, vrais pièges, analogies dans le carrousel, posts sans « Dans le carrousel : », hashtags en français), sans aucune mention de projet personnel.

| Page | Avant | Après |
| --- | --- | --- |
| exemple | voitures (MLCC) : miles par gallon selon la masse, a = −4,6, b = 34 | maisons d'Ames : prix (millions de FCFA) selon la surface (centaines de m²), droite des moindres carrés sur 2 925 ventes de 2006 à 2010, a = 74, b = 4 (calculs/ames.py) ; x = 1,5 → ŷ = 115 (calcul `prediction`) |
| 2 | rappel général | « Nº 01, 02 et 03 : le modèle apprend d'exemples, et prédire le prix d'une maison est une régression. » ; étiquette de la droite déplacée (chevauchement corrigé) |
| 3 | texte abstrait ; axes x, ŷ ; encadré voitures | les deux boutons (venus du post) ; axes surface, prix ; encadré maisons d'Ames |
| 4 | — | « Les règles que le modèle tire des exemples (épisode 01), ici, ce sont deux nombres : a et b. » |
| post | voiture ; « Dans le carrousel : … » ; #LinearRegression | prix de base plus un montant par m² ; promesse sans sommaire ; #RegressionLineaire |

| Nº | Page | Avant | Après |
| --- | --- | --- | --- |
| C1 (relecture 2026-10-30) | post, promesse | « prédit le prix selon la surface, en FCFA. » | « prédit le prix selon la surface, en FCFA au cours BCEAO du 27 octobre 2026. » |

## Demande de l'utilisateur (2026-10-31) : « on parle de régression linéaire alors qu'on ne sait pas ce que c'est ; donner un élément pour comprendre le réglage »

- Page 2, texte : « La régression linéaire prédit $ŷ$, le prix, à partir d'une entrée $x$, la surface : $ŷ$ = $a$·$x$ + $b$. Le réglage $a$ fixe l'inclinaison de la droite, $b$ son ordonnée à l'origine. » → « Une régression prédit un nombre. Linéaire, sa prédiction suit une droite : le prix $ŷ$ selon la surface $x$, $ŷ$ = $a$·$x$ + $b$. $a$ et $b$ sont deux réglages : des nombres à ajuster, comme deux boutons. » (l'inclinaison et l'ordonnée à l'origine restent écrites sur le schéma).
- Page 3, texte : « Pensez à deux boutons. » → « Que fait chaque bouton ? »

## Mises en conformité de la relecture du 2026-10-31

- C1 · Extraits : ajout de `mlcc-ligne` ; page 2, sources : `[mlcc-relation, mlcc-droite, mlcc-ordonnee, ames-surface, ames-prix, bceao-dollar]` → `[mlcc-relation, mlcc-ligne, mlcc-droite, mlcc-ordonnee, mlcc-minimiser, ames-surface, ames-prix, bceao-dollar]` ; texte publié inchangé.

## Décisions de la relecture appliquées (2026-11-01, demande de l'utilisateur : « applique toutes les recommandations »)

- D10 · Page 2 : « selon la surface $x$ » → « selon la seule surface $x$ ».
- D11 · Page 2, sources : + mlcc-glossaire-regression (glossaire MLCC ajouté à la fiche).
- D5 · Page 2, visuel : « $x$ = 1,5 » → « $x$ = 1,5, soit 150 m² » (calcul prediction_surface, calculs/ames.py).
- D4 · Page 2, description : « Pour 150 m² » → « Avec ces réglages arrondis, pour 150 m² » ; valeurs exactes vérifiées : a ≈ 73,6, b ≈ 3,98, ŷ(1,5) ≈ 114,4.
- D1 (option 2) · Page 3, cas 1 : a 0,25, b 2, fantôme 0,7 → a 0,15, b 4, fantôme 0,4 : même droite de départ (a = 0,4, b = 4) des deux côtés.
- D7 · Page 4 : « Les règles que le modèle tire des exemples (épisode 01), ici, ce sont deux nombres : $a$ et $b$. » → « Les règles que le modèle tire des exemples (épisode 01) tiennent ici en deux nombres, $a$ et $b$ ; la forme, une droite, est choisie d'avance. » (extrait mlcc-equation).
- D2 · Page 4, sources : + ds100-theta (Data 100 ajouté à la fiche).
- D8 · Page 4, panneau : « trouver les réglages de ses paramètres » → « trouver les paramètres ».
- D3 · Post, intuition : ajout de « Ici, le prix de base est celui d'une maison de 0 m² : un point de départ du calcul, pas une vente réelle. »
- Gardé comme recommandé : D9 (non).

## Audit éditorial et scientifique de l'utilisateur (2026-11-01)

- 04.2 · Page 2 : « des nombres à ajuster, comme deux boutons » → « à ajuster aux données, comme deux boutons » ; page 3, encadré : « Sur les ventes d'Ames » → « Sur les seules ventes d'Ames ».
- 04.1 · Page 3 : « Le premier, $a$, fait tourner la droite » → « Le premier, $a$, à $b$ fixe, fait tourner la droite ».
- 04.3 · Page 4 : « Pendant l'entraînement, le modèle les calcule lui-même. » → « Pendant l'entraînement, le modèle les ajuste aux exemples. » (mlcc-minimiser : « the model adjusts its bias (b) and weights (w) »).
- 04.4 · Page 4, ligne 3 : « Meilleurs selon quoi ? Selon l'écart entre prédictions et résultats réels : il faut d'abord le mesurer. » → « Meilleurs selon un critère : l'écart entre prédictions et résultats réels, à réduire ; il faut d'abord le mesurer. » ; fin, point 3 : « Entraîner, c'est chercher les meilleurs réglages. » → « …les meilleurs réglages, selon l'écart aux résultats réels. »
- Calculs vérifiés : droite_prix_surface() → a = 74, b = 4 sur 2 925 ventes (maisons de plus de 4 000 pieds carrés écartées) ; 74 × 1,5 + 4 = 115.
- C1 (relecture du 2026-11-01, après l'audit) · Page 3, sources : + ames-ventes, ames-4000, ames-surface, ames-prix, ames-fichier, bceao-dollar (encadré a = 74, b = 4) ; texte publié inchangé.

## Second audit de l'utilisateur (2026-11-01)

- Page 3, encadré : « Sur les seules ventes d'Ames » → « Sur les ventes d'Ames » (retire la coupure de ligne entre « b = » et « 4 », D2 de la relecture ; le contexte reste dit).
- 04.2 · Contrôle graphique : à gauche, la droite pivote autour de son point sur l'axe vertical (cercle) ; les deux panneaux partagent axes et échelle. Conforme.
- 04.3 · Unités : x en centaines de m², ŷ et b en millions de FCFA, a en millions de FCFA par centaine de m² (encadré : « chaque centaine de m² ajoute 74 millions de FCFA »). Conforme.
- Recalcul indépendant sur AmesHousing.txt brut : moindres carrés a = 73,60, b = 3,98 sur 2 925 ventes (maisons de plus de 4 000 pieds carrés écartées, recommandation de De Cock) ; sans ce filtre, a = 70,73, b = 7,82.


## Session de design n° 2 (2026-11-01) : couverture A et lisibilité sur téléphone

Décision de l'utilisateur (A54) : texte en 30 px, aucun texte sous 22 px, limites abaissées à 32 mots (ouverture) et
55 (page de contenu), textes resserrés sans retirer de nuance. Points notables :
- Page 2 : « Une régression prédit un nombre. Linéaire, sa prédiction suit une droite… » → « La régression linéaire prédit le prix ŷ selon la seule surface x : la droite ŷ = a·x + b. a et b s'ajustent aux données, comme des boutons. »
- Couverture : pivot de l'éventail près du bouton tenu par le robot.
- D3 (relecture du 2026-11-01, après resserrage), appliquée car elle répare un chevauchement créé par les étiquettes en 22 px : page 2, origine [110, 380] → [100, 380], échelle [252, 1.2] → [270, 1.2], « $x$ = 1,5, soit 150 m² » → « $x$ = 1,5 (150 m²) ».

## Réécriture du texte du post (2026-11-05, A63)

Demande de l'utilisateur : réécrire le post selon `theta-post/`, textes validés le 2026-11-05. Pages du carrousel inchangées.

- Avant : bloc `linkedin` en quatre parties (commit d57f104).
- Après : bloc `linkedin` en `texte` libre ; rapport dans `theta-post/episodes/brouillons/04_modele-et-parametres_v1.md`.

## Validation du 2026-11-06

Épisode relu et validé par l'utilisateur, qui a demandé le passage à « relu » et l'enregistrement de la relecture. Le sous-agent `relecteur` n'a pas été repassé sur le texte du post réécrit ; `sortie/04/relecture.md` reste le rapport précédent et ses décisions D n'ont pas été arbitrées une à une.

## Compréhension (2026-11-14), passage 1

Décision de l'utilisateur : réécrire l'épisode pour qu'il passe 8,5 en compréhension (lecteur débutant : carrousel
7,8, post 7,75). Propositions des blocages de `sortie/04/comprehension.yaml` appliquées, sans retirer de nuance ;
aucun fait nouveau (Ames, Iowa : extrait ames-ventes ; 74 et 4 : calculs.ames.droite_prix_surface()).

- Compréhension · Couverture, accroche (fiche) : « Un modèle, c'est une fonction avec des boutons de réglage. » → « Un modèle est une règle de calcul munie de boutons ; apprendre, c'est les régler sur des exemples. »
- Compréhension · Page 2, texte : « La régression linéaire prédit le prix $ŷ$ selon la seule surface $x$ : la droite $ŷ$ = $a$·$x$ + $b$. $a$ et $b$ s'ajustent aux données, comme des boutons. » → « La régression linéaire prédit le prix $ŷ$ par une droite, selon la seule surface $x$ ; le chapeau marque une prédiction. Deux boutons, $a$ et $b$, la règlent. » (proposition resserrée à 32 mots ; l'équation reste sur le graphique).
- Compréhension · Page 2, étiquette de b : « $b$ = 4 : l'ordonnée à l'origine » → « $b$ = 4 : la hauteur de départ » (la proposition « … (ordonnée à l'origine) » chevauchait l'étiquette de $x$ sur le rendu ; « ordonnée à l'origine » n'est pas un terme du glossaire).
- Compréhension · Page 3, texte : « Le premier, $a$, à $b$ fixe, fait tourner la droite… Mêmes axes, même droite de départ, en gris. » → « Changer $a$ sans toucher à $b$ fait tourner la droite autour de son point sur l'axe vertical. Changer $b$ la fait monter ou descendre sans tourner. La droite grise est celle de départ. » (proposition resserrée : la page débordait sur le pied de page)
- Compréhension · Page 3, encadré : « Sur les ventes d'Ames de 2006 à 2010, … chaque centaine de m² ajoute 74 millions de FCFA au prix prédit. » → « Sur les ventes d'Ames, ville des États-Unis, de 2006 à 2010, … 100 m² de plus ajoutent 74 millions de FCFA au prix prédit. » (« de maisons » est déjà dans le titre de l'encadré ; resserré pour tenir dans la page).
- Compréhension · Page 4, texte : « Les règles que le modèle tire des exemples (épisode 01) tiennent ici en deux nombres… on les note souvent ensemble $θ$. » → « Qui tourne les boutons ? C'est le rôle de l'entraînement. La forme, une droite, est choisie d'avance ; le modèle ajuste ensuite $a$ et $b$ aux exemples. Ces deux nombres sont ses paramètres, ce qu'il a appris des exemples. On les désigne souvent ensemble par la lettre grecque $θ$ (thêta). »
- Compréhension · Page 4, ligne 01 : « Les paramètres $θ$ : ici $a$ et $b$. » → « Ici, les paramètres $θ$ sont les deux nombres $a$ et $b$. »
- Compréhension · Page 4, ligne 03 : « Meilleurs selon un critère : l'écart entre prédictions et résultats réels, à réduire ; il faut d'abord le mesurer. » → « « Meilleurs » dépend d'un critère : pour chaque maison vendue, l'écart entre le prix prédit par la droite et le vrai prix de vente doit être le plus petit possible. Il faut donc d'abord mesurer cet écart. » (« à réduire » gardé : « le plus petit possible », mlcc-minimiser).
- Compréhension · Page 5, point 03 : « Entraîner, c'est chercher les meilleurs réglages, selon l'écart aux résultats réels. » → « Entraîner, c'est chercher les réglages : l'écart entre prix prédit et vrai prix de vente doit être le plus petit possible. » (mots repris de la page 4).
- Compréhension · Post, paragraphe 2 : « C'est tout ce que garde une droite ajustée sur les ventes d'Ames. Un tel modèle… » → « C'est tout ce que garde une droite tracée au plus près de ces ventes d'Ames, une ville des États-Unis, pour prédire le prix d'une maison selon sa surface. Ce modèle… »
- Compréhension · Post, paragraphe 3 : « Ce qui est choisi : la forme, ici une droite. Ce choix précède l'entraînement. / Ce qui est appris : les paramètres, ici 74 et 4, calculés à partir des exemples. » → « Ce qui est choisi d'avance : la forme, ici une droite. / Ce qui est appris pendant l'entraînement, la phase où le modèle étudie les exemples : les paramètres, ici 74 et 4. »
- Compréhension · Post, paragraphe 4 : « Cette séparation survit au changement d'échelle. Un réseau de neurones a lui aussi une forme choisie d'avance et des paramètres appris, seulement bien plus nombreux. » → « Un réseau de neurones, modèle bien plus complexe qu'une droite, se lit de la même façon : une forme choisie d'avance, des paramètres appris, seulement bien plus nombreux. »
- Compréhension · Post, paragraphe 5 : ajout « Le premier, 74, dit que chaque 100 m² de plus ajoute 74 millions de FCFA au prix prédit. » ; « Elle n'existe pas. Ce 4 n'est pas une vente, c'est un point de départ du calcul. » → « …pour une maison de 0 m², qui n'existe pas. C'est un point de départ du calcul, pas une vente. »
- Compréhension · Post, paragraphe 6 : « Deux gestes très différents, à voir en faisant glisser les pages. » → « La réponse est dans les pages. » (texte ramené sous 220 mots).
- Compréhension · Post, fin : « Il en garde un résumé, avec ce que tout résumé laisse de côté. » → « Ce modèle ne garde aucune vente, seulement un résumé, qui, comme tout résumé, laisse des détails de côté. »

## Relecture du 2026-11-14 (après la réécriture pour la compréhension)

- C1 · Post : « Le premier, 74, dit que chaque 100 m² de plus ajoute 74 millions de FCFA au prix prédit. » → « Le premier, 74 : chaque 100 m² de plus ajoute 74 millions de FCFA au prix prédit (cours BCEAO du 27 octobre 2026). »
- C2 · Post : « 2 925 ventes de maisons en entrée. » → « 2 925 ventes de maisons (2006 à 2010) en entrée. » ; « de ces ventes d'Ames, une ville des États-Unis, » → « de ces ventes d'Ames, ville des États-Unis, ».
- C3 · Post : « …seulement un résumé, qui, comme tout résumé, laisse des détails de côté. » → « …seulement un résumé, qui laisse des détails de côté. »
- Décisions D1 à D5 non appliquées : elles attendent l'utilisateur.

## Décision D1 de la relecture (2026-11-14, accord de l'utilisateur)

Critère écrit maison par maison, impossible à tenir quand deux maisons de même surface ont des prix différents ; le critère porte sur l'ensemble des ventes (Google MLCC, « Linear regression: Loss »).

- Page 4, `lignes[2].sens`, avant : « « Meilleurs » dépend d'un critère : pour chaque maison vendue, l'écart entre le prix prédit par la droite et le vrai prix de vente doit être le plus petit possible. Il faut donc d'abord mesurer cet écart. »
- Après : « « Meilleurs » dépend d'un critère : sur l'ensemble des maisons vendues, l'écart global entre prix prédits et vrais prix de vente doit être le plus petit possible. Il faut donc d'abord mesurer cet écart. »
- Page 5, `points[2]`, avant : « Entraîner, c'est chercher les réglages : l'écart entre prix prédit et vrai prix de vente doit être le plus petit possible. »
- Après : « Entraîner, c'est chercher les réglages : l'écart global entre prix prédits et vrais prix de vente doit être le plus petit possible. »

## Compréhension (2026-11-14), passage 1 sur la note carrousel 8,6 / post 7,62

Lecteur débutant : carrousel 8,6 (au-dessus du seuil), post 7,62. Travail centré sur le post ; carrousel retouché
seulement pour des blocages simples. Aucun fait nouveau ; D1 (pages 4 et 5) gardée telle quelle.

- Compréhension · Page 2, texte : « La régression linéaire prédit le prix $ŷ$ par une droite, selon la seule surface $x$ ; le chapeau marque une prédiction. Deux boutons, $a$ et $b$, la règlent. » → « La régression linéaire prédit le prix $ŷ$ par une droite, selon sa seule surface $x$. Le chapeau dit « prédit ». Deux boutons, $a$ et $b$, la règlent. » (proposition adaptée : elle retirait $x$ et le nom « régression linéaire » ; 32 mots au plus).
- Compréhension · Page 3, texte : « …fait tourner la droite autour de son point sur l'axe vertical. » → « …fait tourner la droite autour du point où elle croise l'axe vertical. » (proposition resserrée pour tenir dans la page).
- Compréhension · Page 4, texte : « Ces deux nombres sont ses paramètres, ce qu'il a appris des exemples. On les désigne souvent ensemble par la lettre grecque $θ$ (thêta). » → « Ces deux nombres s'appellent ses paramètres : ce qu'il apprend des exemples. On les regroupe souvent sous une seule lettre grecque, $θ$ (thêta). » (« comme dans le nom de cette série » non repris : page à 53 mots sur 55).
- Compréhension · Page 4, ligne 03 : proposition non appliquée, la formulation D1 validée par l'utilisateur est gardée.
- Compréhension · Post, accroche : « 2 925 ventes de maisons (2006 à 2010) en entrée. / Deux nombres en sortie : 74 et 4. » → « 2 925 ventes de maisons (2006 à 2010) étudiées. / Deux nombres seulement retenus : 74 et 4. »
- Compréhension · Post, paragraphe 3 : « …les paramètres, ici 74 et 4. » → « …les paramètres, ici les deux nombres 74 et 4. »
- Compréhension · Post, paragraphe sur le réseau de neurones, déplacé après l'explication de 74 et 4 : « Un réseau de neurones, modèle bien plus complexe qu'une droite, se lit de la même façon : une forme choisie d'avance, des paramètres appris, seulement bien plus nombreux. » → « Des modèles bien plus complexes se lisent pareil : une forme choisie d'avance, des paramètres appris, souvent bien plus nombreux. » (terme « réseau de neurones » retiré, non expliqué avant le Nº 37 ; « IA actuelle » de la proposition non repris, non sourcé ; « souvent » repris de la correction proposée en D2, qui reste à trancher).
- Compréhension · Post, paragraphe sur 74 et 4 : « Le premier, 74 : chaque 100 m² de plus ajoute 74 millions de FCFA au prix prédit (cours BCEAO du 27 octobre 2026). Le second réserve une surprise : c'est le prix prédit… » → « Le premier, 74 : chaque 100 m² de plus ajoute 74 millions de francs CFA au prix prédit (converti des dollars au cours BCEAO du 27 octobre 2026). Le second, 4, surprend : c'est le prix prédit… » (sigle FCFA écrit en clair, conversion expliquée ; la description de la monnaie proposée n'est pas reprise, faute d'extrait).
- Compréhension · Post, fin : la synthèse passe avant la question, qui ferme le post : « Que fait chacun de ces nombres à la droite ? La réponse est dans les pages. / Ce modèle ne garde aucune vente, seulement un résumé, qui laisse des détails de côté. » → « Ce modèle ne garde donc aucune vente, seulement un résumé, qui laisse des détails de côté. / Que fait chaque nombre à la droite ? La réponse est dans les pages. » (texte ramené à 220 mots au plus).

## Compréhension (2026-11-14), passage 2

Le lecteur débutant a noté le carrousel 8,42 ; sa note du post (7,88) portait sur `publier/04/texte.txt`, antérieur à
la réécriture du passage 1, et ne compte pas. Un seul blocage simple appliqué au carrousel ; ligne 03 (D1) gardée.

- Compréhension · Page 4, texte : « Qui tourne les boutons ? C'est le rôle de l'entraînement. La forme, une droite, est choisie d'avance ; le modèle ajuste ensuite $a$ et $b$ aux exemples. Ces deux nombres s'appellent ses paramètres : ce qu'il apprend des exemples. On les regroupe souvent sous une seule lettre grecque, $θ$ (thêta). » → « Qui tourne les boutons ? L'entraînement : le modèle règle $a$ et $b$ d'après les exemples. Ces deux nombres s'appellent ses paramètres. Pour les nommer d'un coup, on les note souvent $θ$, la lettre grecque thêta. La forme, ici une droite, est choisie d'avance. » (proposition reprise, « souvent » gardé : extrait ds100-theta).

## Compréhension (2026-11-14), passage 3 (dernier)

Lecteur débutant, lecture du texte à jour : carrousel 8,25, post 8. Propositions appliquées sans retirer de nuance ;
lignes de la page 4 et point 03 de la page 5 (D1) gardés tels quels ; couverture (accroche de la fiche) inchangée.

- Compréhension · Page 2, texte : « La régression linéaire prédit le prix $ŷ$ par une droite, selon sa seule surface $x$. Le chapeau dit « prédit ». Deux boutons, $a$ et $b$, la règlent. » → « Pour prédire le prix $ŷ$ d'une maison selon sa seule surface $x$, on trace une droite : c'est la régression linéaire. Deux boutons, $a$ et $b$, la règlent. » (proposition adaptée : « seule surface » et le nom « régression linéaire » gardés ; « plus la surface grandit, plus le prix monte » non repris, vrai seulement pour $a$ positif ; 32 mots).
- Compréhension · Page 3, texte : « Changer $a$ sans toucher à $b$ fait tourner la droite autour du point où elle croise l'axe vertical. Changer $b$ la fait monter ou descendre sans tourner. » → « Changer $a$ incline la droite : elle pivote autour de son point de départ, à gauche du graphique. Changer $b$ la fait seulement monter ou descendre. »
- Compréhension · Page 3, encadré : « FCFA » → « francs CFA » essayé, puis retiré : la ligne de plus poussait le pied de page hors de la page (sigle gardé, comme sur l'axe de la page 2).
- Compréhension · Page 4, texte : « Ces deux nombres s'appellent ses paramètres. Pour les nommer d'un coup, on les note souvent $θ$, la lettre grecque thêta. La forme, ici une droite, est choisie d'avance. » → « Ces deux nombres s'appellent ses paramètres ; on les note souvent ensemble $θ$, la lettre grecque thêta. La forme, ici une droite, n'est pas apprise : elle est choisie d'avance. »
- Compréhension · Post, paragraphe 2 : « C'est tout ce que garde une droite tracée au plus près de ces ventes d'Ames, ville des États-Unis, pour prédire le prix d'une maison selon sa surface. Ce modèle se lit en deux parties : » → « Ces deux nombres décrivent une droite, tracée au plus près de ces ventes d'Ames, ville des États-Unis, pour prédire le prix d'une maison d'après sa surface. Cette droite est un modèle, une règle de calcul. Elle a deux parties : » (« au plus près » gardé ; « règle de calcul » vient de l'accroche de la couverture).
- Compréhension · Post, paragraphe 3 : « Ce qui est appris pendant l'entraînement, la phase où le modèle étudie les exemples : les paramètres, ici les deux nombres 74 et 4. » → « Ce qui est appris des exemples pendant l'entraînement : les paramètres, ici 74 et 4. » (longueur).
- Compréhension · Post, paragraphe sur 74 et 4 : « chaque 100 m² de plus ajoute 74 millions de francs CFA au prix prédit (converti des dollars au cours BCEAO du 27 octobre 2026). Le second, 4, surprend : c'est le prix prédit pour une maison de 0 m², qui n'existe pas. C'est un point de départ du calcul, pas une vente. » → « 100 m² de plus ajoutent 74 millions de francs CFA au prix prédit (converti des dollars au cours de la banque centrale BCEAO du 27 octobre 2026). Le second, 4, est le prix prédit pour 0 m², une maison qui n'existe pas : un point de départ du calcul, pas une vente. » (BCEAO : Banque Centrale des États de l'Afrique de l'Ouest, site de l'extrait bceao-dollar ; « banque centrale d'Afrique de l'Ouest » de la proposition réduit à « banque centrale » pour la longueur).
- Compréhension · Post, paragraphe sur les modèles complexes : « Des modèles bien plus complexes se lisent pareil : … » → « Les modèles bien plus complexes se lisent pareil : … » (« comme ceux qui reconnaissent des images » non repris, non sourcé ; D2 reste à trancher).
- Compréhension · Post, synthèse : « Ce modèle ne garde donc aucune vente, seulement un résumé, qui laisse des détails de côté. » → « En somme, le modèle ne garde aucune vente, seulement deux nombres qui résument la tendance et laissent des détails de côté. »
