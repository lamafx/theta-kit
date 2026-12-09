# Corrections de l'épisode 05

## Production (contrôles automatiques et rendu)

- Page 4 (formule) : « rôle Formule : une formule dans le panneau, un symbole par ligne ». Avant : une ligne sans symbole « La MSE est le coût le plus courant en régression, pas le seul. » Après : la nuance passe dans le texte : « …l'erreur quadratique moyenne (MSE), le coût le plus courant en régression, pas le seul. »
- Page 5 (comparaison) : « le nombre « 030 » ne vient d'aucun calcul ». Le contrôle lisait « 1 030 » comme deux nombres ; corrigé dans serie/verification.py (A51), texte inchangé.
- Termes d'épisodes suivants (avertissements) : « la valeur réelle » → « le résultat réel » (pages 2 et 7, mots de l'épisode 04) ; « seule la distance compte » → « seul l'écart compte » (page 3).
- Page 7 : « a un creux : la meilleure droite. » → « a un creux : la droite au coût le plus faible. » (mots de la page 6) ; « Pourquoi élève-t-on chaque erreur au carré ? » → « Pourquoi élever chaque erreur au carré ? » (mots de la page 3).
- Page 2 : 40 mots sur 40 ; « c'est regarder toutes ses erreurs à la fois. » → « c'est regarder toutes ses erreurs. »
- Page 3 (rendu) : l'étiquette de la ligne encadrée chevauchait la ligne du dessus ; fenêtre sur la colonne des carrés, étiquette « les carrés ».
- Page 5 (rendu) : l'étiquette « surface » était coupée ; cadre de 300 à 320 px de haut.

## Mises en conformité de la relecture (sortie/05/relecture.md)

- C1 · Page 3 : « en millions de FCFA. » → « en millions de FCFA au cours du 27 octobre 2026. »
- C2 · Page 5 : « toutes les ventes d'Ames. » → « toutes les ventes d'Ames de 2006 à 2010. »
- C3 · Page 5 : « a le coût le plus faible. » → « a le coût le plus faible des deux. »
- C4 · Page 4 : ligne ajoutée : Σ, « la somme sur les exemples, de $i$ = 1 à $n$ ».
- C5 · Page 3 : sources de la page complétées par mlcc-aberrant et d2l-anomalies (texte publié inchangé).
- C6 · Post, intuition : « La fonction de coût fait ce résumé : elle élève chaque erreur au carré, puis en fait la moyenne. » → « La fonction de coût fait ce résumé ; la plus courante en régression élève chaque erreur au carré, puis en fait la moyenne. »

## Demande de l'utilisateur (2026-10-31)

- Page 4, formule : `J = (1/n) Σ [(ŷ_i − y_i)²]` → `J = {1}/{n} Σ [(ŷ_i − y_i)²]` : la fraction s'affiche empilée, Σ droit et agrandi. Formule inchangée sur le fond : la relecture reste valable, elle n'a pas été relancée.

## Décisions de la relecture appliquées (2026-11-01, demande de l'utilisateur : « applique toutes les recommandations »)

- D2 · Page 3 : « Voici les trois maisons… Le carré rend chaque erreur positive : trop haut ou trop bas, seul l'écart compte. » → « Les trois maisons… Ici, les trois prédictions sont trop hautes ; une trop basse donnerait une erreur négative, que le carré rend positive. »
- D3 · Page 6 : « Tracés ensemble, ces coûts forment une courbe en U. » → « Pour une droite et la MSE, ces coûts forment une courbe en U. » ; post : « la meilleure droite » → « la droite au coût le plus faible ».
- D4 · Page 6 : « $a$ = 74 » → « $a$ ≈ 74 ».
- D5 · Page 5 : ajout de « Les points ne sont pas dessinés : seul $J$ tranche. » (la forme manquante reste en A50).
- Gardé comme recommandé : D1 (option A).

## Audit éditorial et scientifique de l'utilisateur (2026-11-01)

- 05.1 · Page 2 : « L'écart vertical entre les deux, $ŷ$ − $y$, est l'erreur (résidu) de la prédiction. » → « L'écart signé $ŷ$ − $y$ est l'erreur (résidu) ; sans signe, c'est la distance verticale au point. » (+ extrait mlcc-distance) ; fin, point 1 : « l'écart vertical $ŷ$ − $y$ entre la droite et le résultat réel » → « l'écart signé $ŷ$ − $y$ entre la prédiction et le résultat réel ». Convention de signe gardée (décision D1).
- 05.4 · Page 5 : « $J$ calculé sur toutes les ventes d'Ames de 2006 à 2010. » → « $J$ calculé cette fois sur les ventes d'Ames de 2006 à 2010, pas sur les trois maisons. » (« toutes » retiré : 2 925 ventes sur 2 930, les maisons de plus de 4 000 pieds carrés étant écartées.)
- 05.5 et 05.6 · Page 6 : « Son creux est la droite au coût le plus faible : sur les ventes d'Ames, $a$ ≈ 74 » → « Son creux est la droite au coût le plus faible, pour $b$ = 4 et ces ventes d'Ames : $a$ ≈ 74 » ; axe : « réglage $a$ » → « réglage $a$ ($b$ = 4) ».
- 05.2 · Calculs vérifiés (calculs.cout) : erreurs 3, 7, 25 et carrés 9, 49, 625 ; 25 / 7 ≈ 3,57 (« trois fois et demie ») ; 625 / 49 ≈ 12,76 (« près de treize fois ») ; J(74) = 1 030, J(40) = 3 433 (rapport 3,33) ; creux en a = 74 pour b = 4. Inchangés.

## Second audit de l'utilisateur (2026-11-01) : vérifications, aucun texte changé

Recalcul indépendant de calculs/, sur AmesHousing.txt brut (2 930 ventes, 2 925 gardées après le filtre de 4 000 pieds carrés), x en centaines de m², y en millions de FCFA (588,30 FCFA par dollar) :
- J(74, 4) = 1 030,2 et J(40, 4) = 3 433,4 (rapport 3,33) : la page dit 1 030 et 3 433.
- b = 4 fixé : creux analytique a* = Σx(y − 4) / Σx² = 73,59, confirmé par balayage de a de 0 à 150 au pas de 0,01 ; J* = 1 029,9 ; J(73) = 1 030,6, J(75) = 1 034,1. « a ≈ 74 » est bien le minimum à b = 4, pas seulement la meilleure des deux droites.
- 25 / 7 = 3,571 ; 625 / 49 = 12,755.
- Formule de la page 4 : rendu lisible (fraction empilée, indices, carré).
- Sans le filtre de 4 000 pieds carrés : J(74, 4) = 1 107,9, J(40, 4) = 3 487,8, creux en a = 73,19. Les valeurs publiées dépendent donc de ce filtre, qui n'est pas dit dans le carrousel.

## Retours éditoriaux de l'utilisateur (2026-11-01, troisième passage)

- Couverture, titre (choix de l'utilisateur) : « Mesurer l'erreur d'une droite. » (titre de l'ouverture) → « Comment une IA sait-elle qu'elle se trompe ? » ; l'ouverture garde « Mesurer l'erreur d'une droite. ».
- Convention de signe · Page 2 : « L'écart signé ŷ − y est l'erreur (résidu) ; sans signe, c'est la distance verticale au point. » → « L'erreur (résidu) est ŷ − y, souvent y − ŷ en statistique ; sans signe, c'est la distance verticale. » (extrait nist-residu, NIST/SEMATECH e-Handbook ajouté à la fiche) ; fin, point 1 aligné : « L'erreur (résidu) : ŷ − y, souvent y − ŷ en statistique ; sans signe, la distance verticale. » Remplace la décision D1 de la relecture.
- Courbe en U · Page 6, titre : « Toutes les droites : une courbe en U. » → « Toutes les inclinaisons : une courbe en U. » (D2 de la relecture) ; texte : « Son creux est la droite au coût le plus faible, pour b = 4 et ces ventes d'Ames : a ≈ 74, celle de l'épisode 04. Entraîner, c'est chercher ce creux. » → « Son creux donne le meilleur réglage a quand b = 4, sur ces ventes d'Ames : a ≈ 74, comme dans l'épisode 04. Entraîner, c'est chercher le creux pour a et b ensemble. » Ici, le creux à b = 4 (a = 73,59) coïncide, à l'arrondi, avec le minimum pour a et b ensemble (a = 73,60, b = 3,98).
- Coûts J = 1 030 et 3 433 : déjà recalculés sur le fichier brut (section précédente) ; inchangés.


## Session de design n° 2 (2026-11-01) : couverture A et lisibilité sur téléphone

Décision de l'utilisateur (A54) : texte en 30 px, aucun texte sous 22 px, limites abaissées à 32 mots (ouverture) et
55 (page de contenu), textes resserrés sans retirer de nuance. Points notables :
- Page 2 : « Juger une droite, c'est regarder toutes ses erreurs. » retiré ; signe et convention gardés.
- Page 3 : « Les trois maisons de l'épisode 02, la droite de l'épisode 04 » → « En millions de FCFA (cours du 27 octobre 2026). Les trois prédictions… » ; calculs inchangés.
- Page 4 : texte resserré ; ligne de légende « J : le coût de la droite » retirée (J défini dans le texte).
- Page 6 : « chaque droite a son coût J » fondu dans la phrase sur la courbe en U.
- Visuels : page 2 cadre 432 px ; page 5 cadre 320 → 300 px.
- D1 et D2 (relecture du 2026-11-01, après resserrage), appliquées car elles rétablissent ce que le resserrage avait retiré : page 3, la droite de l'épisode 04 renommée (texte du relecteur) ; page 6, « sur ces ventes » → « sur ces ventes d'Ames », et espaces insécables dans « b = 4 ».

## Réécriture du texte du post (2026-11-05, A63)

Demande de l'utilisateur : réécrire le post selon `theta-post/`, textes validés le 2026-11-05. Pages du carrousel inchangées.

- Avant : bloc `linkedin` en quatre parties (commit d57f104).
- Après : bloc `linkedin` en `texte` libre ; rapport dans `theta-post/episodes/brouillons/05_la-fonction-de-cout_v1.md`.

## Validation du 2026-11-06

Épisode relu et validé par l'utilisateur, qui a demandé le passage à « relu » et l'enregistrement de la relecture. Le sous-agent `relecteur` n'a pas été repassé sur le texte du post réécrit ; `sortie/05/relecture.md` reste le rapport précédent et ses décisions D n'ont pas été arbitrées une à une.

## Réécriture pour la compréhension (2026-11-14, lecteur débutant : 7,75 carrousel, 7,6 post)

Décision de l'utilisateur : réécrire l'épisode pour qu'il passe 8,5. Propositions de `sortie/05/comprehension.yaml`, resserrées pour tenir les limites de mots ; aucune nuance retirée (la convention de signe passe de la page 2 à la page 4). Extraits ajoutés le 2026-11-14 : mlcc-sans-signe, mlcc-mae, d2l-regression-nombre.

- Compréhension · Page 2 : « L'erreur (résidu) est $ŷ$ − $y$, souvent $y$ − $ŷ$ en statistique ; sans signe, c'est la distance verticale. » → « L'erreur, ou résidu, est $ŷ$ − $y$. Sans son signe, c'est la longueur du pointillé. »
- Compréhension · Page 3 : « Ses prédictions sont trop hautes ; trop basse, l'erreur serait négative : le carré la rend positive. Il grossit les grosses erreurs : l'erreur d'Old Town… » → « Prédire trop bas rendrait l'erreur négative ; le carré la rend positive : seul l'écart compte. Il grossit les grosses erreurs : celle d'Old Town… » (extrait mlcc-sans-signe ; la proposition « une erreur négative compenserait une positive dans une somme » n'est couverte par aucun extrait : reformulée sans elle).
- Compréhension · Page 4, texte : « … par le nombre d'exemples : c'est la fonction de coût $J$, ici l'erreur quadratique moyenne (MSE), la plus courante en régression, pas la seule. » → « … par le nombre d'exemples. C'est la fonction de coût $J$ ; ici, l'erreur quadratique moyenne (MSE), « quadratique » voulant dire « au carré ». C'est la plus courante en régression, pas la seule. »
- Compréhension · Page 4, ligne Σ : « la somme sur les exemples, de $i$ = 1 à $n$ » → « la somme sur les exemples, numérotés $i$ = 1, 2, 3… jusqu'à $n$ ».
- Compréhension · Page 4, ligne du carré : « le carré de l'erreur sur l'exemple $i$ » → « le carré de l'erreur ; le petit $i$ en bas donne le numéro de l'exemple. Écrite $y$ − $ŷ$, comme souvent en statistique, elle a le même carré » (convention de signe déplacée de la page 2, extrait nist-residu).
- Compréhension · Page 4, ligne $n$ : « le nombre d'exemples » → « le nombre d'exemples ($n$ = 3 pour les maisons de la page 3) ». L'exemple chiffré proposé ($J$ = (9 + 49 + 625) / 3 ≈ 228, calculs.cout.cout_maisons) n'a pas été gardé : une ligne de plus fait déborder la page, et 228 ne peut pas être justifié par le contrôle des nombres (aucun visuel de la page ne porte ce calcul).
- Compréhension · Page 5 : « Même $b$ = 4, deux inclinaisons $a$, et $J$ calculé cette fois sur les ventes d'Ames de 2006 à 2010, pas sur les trois maisons. … seul $J$ tranche. » → « Gardons $b$ = 4 et comparons deux inclinaisons $a$. Cette fois, $J$ est calculé sur les ventes d'Ames de 2006 à 2010, non plus sur trois maisons. … seul $J$ les départage. La droite de l'épisode 04 a le plus petit coût. » (« a le coût le plus faible des deux » resserré : la page débordait)
- Compréhension · Page 6 : « Gardons $b$ = 4 et faisons varier $a$ : pour une droite et la MSE, les coûts $J$ forment un U. » → « Gardons $b$ = 4 et faisons varier $a$. Avec une droite et la MSE, les coûts $J$ forment un U. »
- Compréhension · Fin, point 1 : « L'erreur (résidu) : $ŷ$ − $y$, souvent $y$ − $ŷ$ en statistique ; sans signe, la distance verticale. » → « L'erreur, ou résidu, est $ŷ$ − $y$ : l'écart entre ce que la droite prédit et le résultat réel. »
- Compréhension · Post, accroche : « Quand on élève les erreurs au carré, une seule erreur de 25 pèse autant que 625 erreurs de 1. » → « Une IA qui estime le prix des maisons se trompe. On mesure souvent ses erreurs au carré : une seule erreur de 25 pèse autant que 625 erreurs de 1. »
- Compréhension · Post, paragraphe 4 : « Une fonction de coût ne se contente donc pas de mesurer. Elle dit… » → « La façon de compter les erreurs s'appelle la fonction de coût. Elle ne se contente donc pas de mesurer : elle dit… »
- Compréhension · Post, paragraphe 5 : « L'erreur quadratique moyenne, la plus courante en régression, lui dit d'éviter… » → « En régression, c'est-à-dire pour prédire un nombre comme un prix, la plus courante est l'erreur quadratique moyenne : la moyenne des erreurs au carré. Elle dit au modèle d'éviter… » (extrait d2l-regression-nombre) ; « C'est gênant quand ce point isolé est une anomalie : il tire le modèle vers lui, ce que l'erreur absolue moyenne fait bien moins. » → « C'est gênant quand ce grand écart vient d'une maison hors norme, une anomalie : elle tire le modèle vers elle. L'erreur absolue moyenne, la moyenne des erreurs prises sans leur signe, se laisse bien moins tirer. » (extrait mlcc-mae ; « sans le carré » de la proposition remplacé par « prises sans leur signe », plus exact).
- Compréhension · Fin, point 3 : « la droite au coût le plus faible » → « la droite au plus petit coût » (mêmes mots que la page 5).

## Relecture du 2026-11-14 : mise en conformité appliquée

- C1 · Page 3 : « (cours du 27 octobre 2026) » → « (cours BCEAO du 27 octobre 2026) ». Décisions D1 et D2 non appliquées : elles attendent l'utilisateur.

## Réécriture pour la compréhension, deuxième passage (2026-11-14, lecteur débutant : 7,75 carrousel, 7,62 post)

Le post a été noté sur `publier/05/texte.txt`, qui date d'avant la réécriture (ses blocages citent l'ancienne accroche ; leurs propositions sont déjà appliquées dans le bloc `linkedin`) : post inchangé. Carrousel : propositions appliquées sans retirer les nuances qu'elles faisaient tomber (droite de l'épisode 04 et cours BCEAO daté en page 3 ; « fonction de coût », « ici » et « la plus courante en régression, pas la seule » en page 4 ; « cette fois … pas sur trois maisons » et « les points ne sont pas dessinés » en page 5 ; « avec une droite et la MSE » et « ces ventes d'Ames » en page 6) ; aucun chiffre écrit à la main (« 3,5 » et « 13 » de la proposition gardés en toutes lettres).

- Compréhension · Page 2 : « L'erreur, ou résidu, est $ŷ$ − $y$. Sans son signe, c'est la longueur du pointillé. » → « L'erreur, ou résidu, est l'écart $ŷ$ − $y$ ; sa longueur est celle du pointillé. »
- Compréhension · Page 3 : « Prédire trop bas rendrait l'erreur négative ; le carré la rend positive : seul l'écart compte. Il grossit les grosses erreurs : … son carré près de treize fois. » → « Prédire trop bas donne une erreur négative ; le carré la rend positive. Il grossit aussi les grandes erreurs : … mais son carré presque treize fois. »
- Compréhension · Page 4 : « C'est la fonction de coût $J$ ; ici, l'erreur quadratique moyenne (MSE), « quadratique » voulant dire « au carré ». C'est la plus courante en régression, pas la seule. Plus $J$ est petit, mieux la droite suit les données. » → « C'est la fonction de coût $J$ : plus il est petit, mieux la droite suit les données. Ici, c'est l'erreur quadratique moyenne (MSE), « quadratique » voulant dire « au carré » : la plus courante en régression, pas la seule. »
- Compréhension · Page 4, ligne Σ : « la somme sur les exemples, numérotés $i$ = 1, 2, 3… jusqu'à $n$ » → « « sigma » : on additionne sur les exemples numéro 1, 2, 3… jusqu'à $n$ » (une seule ligne : la page déborde sinon).
- Compréhension · Page 5 : « Gardons $b$ = 4 et comparons deux inclinaisons $a$. Cette fois, $J$ est calculé sur … non plus sur trois maisons. Les points ne sont pas dessinés : seul $J$ les départage. La droite de l'épisode 04 a le plus petit coût. » → « Ces deux droites ne diffèrent que par leur inclinaison $a$ ($b$ = 4). Leur coût $J$ porte cette fois sur les ventes d'Ames de 2006 à 2010, pas sur trois maisons. Les points ne sont pas dessinés : la droite au plus petit $J$ suit le mieux ces ventes. » (« toutes les ventes » de la proposition non repris : 2 925 ventes sur 2 930, audit 05.4).
- Compréhension · Page 5, encadré : « $J$ s'exprime en millions de FCFA au carré : il sert à comparer des droites, pas à lire un prix. » → « $J$ n'est pas un prix : il sert à comparer des droites. Son unité est le million de FCFA au carré. »
- Compréhension · Page 6 : « Gardons $b$ = 4 et faisons varier $a$. Avec une droite et la MSE, les coûts $J$ forment un U. Son creux donne le meilleur $a$ quand $b$ = 4, sur ces ventes d'Ames : $a$ ≈ 74, comme dans l'épisode 04. Entraîner, c'est chercher le creux pour $a$ et $b$ ensemble. » → « Gardons $b$ = 4 et calculons le coût $J$ de chaque inclinaison $a$. Avec une droite et la MSE, cela dessine un U. Son creux, $a$ ≈ 74, est la meilleure inclinaison pour ces ventes d'Ames, comme dans l'épisode 04. Entraîner, c'est chercher ce creux pour $a$ et $b$ ensemble. » (b = 4 reste posé dans la première phrase et sur l'axe.)
- Compréhension · Fin, point 2 : « grossit les grosses erreurs » → « grossit les grandes erreurs » (mêmes mots que la page 3).

## Réécriture pour la compréhension, troisième passage (2026-11-14, lecteur débutant : 7,92 carrousel, 7,88 post)

Propositions appliquées en gardant les nuances qu'elles faisaient tomber : en page 3, la droite de l'épisode 04 et le cours BCEAO daté restent (C1), et « 25 devient 625, 7 devient 49 » n'est pas repris (ces nombres, écrits dans le texte, ne passent pas le contrôle des nombres) ; en page 5, « toutes les ventes » n'est pas repris (audit 05.4) ; en page 6, « avec une droite et la MSE », « ces ventes d'Ames », « ≈ » et « pour $a$ et $b$ ensemble » restent ; en page 4, l'exemple chiffré ne tient pas (page pleine). Dans le post, l'erreur de 25 n'est pas dite « trop bas » (celle d'Old Town est trop haute) et l'exemple reste hypothétique, sans monnaie, donc sans cours à dater.

- Compréhension · Page 2 : « L'erreur, ou résidu, est l'écart $ŷ$ − $y$ ; sa longueur est celle du pointillé. » → « … le vrai résultat est $y$. L'erreur est l'écart $ŷ$ − $y$ : sa longueur est celle du pointillé. On l'appelle aussi résidu. »
- Compréhension · Page 3 : « Prédire trop bas donne une erreur négative ; le carré la rend positive. Il grossit aussi les grandes erreurs : … mais son carré presque treize fois. » → « Droite de l'épisode 04, en millions de FCFA (…). Une prédiction trop basse donne une erreur négative ; le carré la rend positive. Il grossit aussi les grandes erreurs : … son carré presque treize fois. »
- Compréhension · Page 4 : « … divise par le nombre d'exemples. … Ici, c'est l'erreur quadratique moyenne (MSE), « quadratique » voulant dire « au carré » : la plus courante en régression, pas la seule. » → « … divise par leur nombre. … Ici, c'est l'erreur quadratique moyenne (MSE), la plus courante pour prédire un nombre, pas la seule. « Quadratique » signifie « au carré ». » (extraits d2l-regression et d2l-regression-nombre).
- Compréhension · Page 4, ligne Σ : « « sigma » : on additionne sur les exemples numéro 1, 2, 3… jusqu'à $n$ » → « « somme » : on additionne les exemples numéro 1, 2, 3… jusqu'à $n$ ».
- Compréhension · Page 5 : « Ces deux droites ne diffèrent que par leur inclinaison $a$ ($b$ = 4). Leur coût $J$ porte cette fois sur … pas sur trois maisons. Les points ne sont pas dessinés : la droite au plus petit $J$ suit le mieux ces ventes. » → « Voici deux droites jugées cette fois sur les ventes d'Ames de 2006 à 2010, pas sur trois maisons. Seule leur inclinaison $a$ change ($b$ = 4). Les points ne sont pas dessinés : le plus petit $J$ désigne la droite qui suit le mieux ces ventes. »
- Compréhension · Page 6 : « Gardons $b$ = 4 et calculons le coût $J$ de chaque inclinaison $a$. Avec une droite et la MSE, cela dessine un U. Son creux, $a$ ≈ 74, est la meilleure inclinaison pour ces ventes d'Ames, comme dans l'épisode 04. Entraîner, c'est chercher ce creux pour $a$ et $b$ ensemble. » → « Gardons $b$ = 4 et calculons le coût $J$ de nombreuses inclinaisons $a$. Avec une droite et la MSE, ces coûts forment un U. Son point le plus bas, $a$ ≈ 74, est la meilleure inclinaison pour ces ventes d'Ames. Entraîner, c'est chercher ce point pour $a$ et $b$ ensemble. »
- Compréhension · Post, accroche : « On mesure souvent ses erreurs au carré : une seule erreur de 25 pèse autant que 625 erreurs de 1. » → « Si l'on met ses erreurs au carré, une erreur de 25 millions pèse autant que 625 erreurs d'un million. »
- Compréhension · Post, calcul : « Avec le carré : 25² = 625, soit 625 erreurs de 1. / Sans le carré (valeur absolue) : 25, soit 25 erreurs de 1. » → « Avec le carré (l'erreur multipliée par elle-même) : 25 × 25 = 625, autant que 625 erreurs d'un million. / Sans le carré, en gardant seulement la taille de l'erreur : 25, autant que 25 erreurs d'un million. »
- Compréhension · Post, paragraphe 4 : « Elle ne se contente donc pas de mesurer » → « Elle ne fait pas que mesurer » (« donc » sans antécédent).
- Compréhension · Post, paragraphe 5 coupé en deux : « En régression, c'est-à-dire pour prédire un nombre comme un prix, la plus courante est … C'est gênant quand ce grand écart vient d'une maison hors norme… » → « Pour prédire un nombre comme un prix, la plus courante est l'erreur quadratique moyenne : la moyenne des erreurs au carré. Elle pousse le modèle à éviter d'abord les grands écarts, ce qui est utile quand une grosse erreur coûte cher. / Son défaut : une maison hors norme, une anomalie, tire le modèle vers elle. La moyenne des erreurs prises sans leur signe, l'erreur absolue moyenne, s'en laisse bien moins tirer. »
