# Relecture · Nº 05 · La fonction de coût

Relu le 2026-11-14 sur `contenu/05.yaml`, la fiche, `sources/05/extraits.yaml`, `sortie/05/verification.md` et
les pages rendues. Chaque extrait a été relu en ligne ce jour ; les trois maisons du tableau ont été vérifiées
dans le fichier de données original, et les coûts recalculés avec `calculs/cout.py`.

Avertissement scientifique en tête : aucun. Les quatre questions ont une réponse pour chaque page (voir la
dernière section). Un désaccord de convention entre sources (signe du résidu) est exposé en D1 ; il est déjà
nuancé à la page 4.

## Mises en conformité (appliquées automatiquement)

**C1 · Page 3, champ `texte` : le cours de conversion ne nomme pas la BCEAO.**

- Constat : le texte dit « cours du 27 octobre 2026 » ; la charte demande « cours BCEAO du … » pour tout
  montant converti en FCFA (les épisodes 02 et 04 l'écrivent ainsi).
- Source : `charte/regles-redaction.md`, « Les montants et les légendes » : « le texte ou le post dit « au cours
  BCEAO du … » » ; extrait `bceao-dollar` (BCEAO, Cours de référence des principales devises contre Franc CFA,
  https://www.bceao.int/fr/cours/cours-de-reference-des-principales-devises-contre-franc-cfa).
- Avant : « Droite de l'épisode 04, millions de FCFA (cours du 27 octobre 2026). »
- Après : « Droite de l'épisode 04, millions de FCFA (cours BCEAO du 27 octobre 2026). »
- Règle appliquée : montant en FCFA daté et sourcé, libellé de la charte. La page passe de 54 à 55 mots, à la
  limite (55) sans la dépasser.

## Décisions de l'utilisateur

**D1 · Pages 2 et 7 : le « résidu » est défini comme ŷ − y, alors qu'en statistique le résidu est y − ŷ.**

- Constat : page 2 (`texte`) et page 7 (point 1) écrivent « L'erreur, ou résidu, est ŷ − y ». Les sources
  divergent sur le sens de la soustraction : D2L écrit la prédiction d'abord, le NIST et le MLCC la valeur
  réelle d'abord. La page 4 le dit déjà (« Écrite y − ŷ, comme souvent en statistique, elle a le même carré »).
- Sources vérifiées :
  - NIST/SEMATECH e-Handbook of Statistical Methods, 4.4.4, https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd44.htm :
    « The residuals from a fitted model are the differences between the responses observed … » ; formule
    e_i = y_i − f(x_i ; β̂).
  - D2L 3.1, https://d2l.ai/chapter_linear-regression/linear-regression.html : l⁽ⁱ⁾(w, b) = ½ (ŷ⁽ⁱ⁾ − y⁽ⁱ⁾)².
  - MLCC, Loss, https://developers.google.com/machine-learning/crash-course/linear-regression/loss : MSE =
    1/N Σ (actual value − predicted value)².
- Correction proposée (option B, page 7, point 1) :
  - Avant : « L'erreur, ou résidu, est $ŷ$ − $y$ : l'écart entre ce que la droite prédit et le résultat réel. »
  - Après : « L'erreur, ou résidu, est l'écart entre ce que la droite prédit et le résultat réel : $ŷ$ − $y$ ici, souvent $y$ − $ŷ$ en statistique. »
- Option recommandée : **A, ne rien changer**. La série suit la convention de D2L, le tableau de la page 3 est
  cohérent avec ŷ − y (65 − 62 = 3), et la page 4 signale l'autre convention avant la fin ; le carré, seul
  utilisé ensuite, est le même. Option B : rappeler les deux conventions sur la page de fin (rien de nouveau,
  la page 4 l'a dit).
- Décision : oui (A) / non / autre (B)

**D2 · Pages 6 et 7 : le creux unique de J n'est appuyé par aucun extrait.**

- Constat : page 6 (`texte`, « les coûts J forment un U. Son creux donne le meilleur a ») et page 7 (point 3,
  « a un creux ») affirment un creux unique. Le calcul le montre (`calculs.cout.cout_selon_a`, parabole exacte),
  mais les extraits cités (`d2l-minimiser`, `ames-ventes`) disent seulement qu'entraîner, c'est minimiser.
- Source vérifiée : D2L 3.1, « Analytic Solution », https://d2l.ai/chapter_linear-regression/linear-regression.html :
  « then there will be just one critical point on the loss surface and it corresponds to the minimum of the
  loss over the entire domain » (à condition que la matrice des entrées soit de plein rang).
- Correction proposée : aucune modification des pages ; ajouter l'extrait à `sources/05/extraits.yaml` et le
  citer dans `sources` de la page 6 :
  ```yaml
  - id: d2l-creux-unique
    reference: https://d2l.ai/chapter_linear-regression/linear-regression.html
    lu_sur: https://d2l.ai/chapter_linear-regression/linear-regression.html
    lu_le: 2026-11-14
    extrait: then there will be just one critical point on the loss surface and it corresponds to the minimum of the loss over the entire domain
    appuie: "Page 6 et fin : avec une droite et la MSE, J a un seul creux (D2L, « Analytic Solution », matrice de plein rang)."
  ```
  Page 6, `sources` : avant `[d2l-minimiser, ames-ventes]`, après `[d2l-minimiser, d2l-creux-unique, ames-ventes]`.
- Option recommandée : **oui**, la règle « aucune affirmation sans source » est alors tenue par une source de la
  fiche, sans toucher au texte. Autre option : laisser le calcul seul en appui.
- Décision : oui / non / autre

## Contrôles automatiques (serie verifier)

Recopie de `sortie/05/verification.md` :

- Résultat : aucune erreur bloquante, 8 avertissements.
- Avertissements :
  - page 2 (ouverture) : 30 mots, proche de la limite de 32
  - page 3 (mécanisme) : 54 mots, proche de la limite de 55
  - page 4 (formule) : 55 mots, proche de la limite de 55
  - page 5 (comparaison) : 50 mots, proche de la limite de 55
  - page 6 (mécanisme) : 55 mots, proche de la limite de 55
  - page 4 (formule) : titre : « moyenne » est le terme « moyenne μ », introduit à l'épisode 13 (mot courant : vérifier le sens)
  - page 4 (formule) : texte : « moyenne » est le terme « moyenne μ », introduit à l'épisode 13 (mot courant : vérifier le sens)
  - page 7 (fin) : point 3 : « moyenne » est le terme « moyenne μ », introduit à l'épisode 13 (mot courant : vérifier le sens)

Note sur les trois derniers : « moyenne » est employé au sens courant (additionner puis diviser par le nombre
d'exemples, dit en toutes lettres page 4), sans le symbole μ ; la MSE est définie ainsi par le MLCC (« The
average of L2 losses across a set of N examples »). Pas de changement nécessaire. Après C1, la page 3 sera à
55 mots.

## Affirmations et sources

| Page | Affirmation | Extrait | Vérifiée sur |
| --- | --- | --- | --- |
| 2 | L'erreur compare la prédiction ŷ et le résultat réel y | mlcc-difference | MLCC Loss, lu le 2026-11-14, mot pour mot |
| 2 | Sans son signe, l'erreur est une distance (longueur du pointillé) | mlcc-distance | MLCC Loss, mot pour mot |
| 2 | Résidu = ŷ − y | d2l (formule 3.1.5) ; nist-residu en sens inverse | D2L 3.1 et NIST 4.4.4 : voir D1 |
| 3 | Prix des trois maisons : 62, 141, 57 millions de FCFA | ames-prix, bceao-dollar | AmesHousing.txt téléchargé le 2026-11-14 : Order 2 NAmes 896 pi² 105 000 $ ; 267 CollgCr 2 098 pi² 240 000 $ ; 171 OldTown 1 140 pi² 96 500 $ (ventes de 2010) ; × 588,30 = 61,8 / 141,2 / 56,8 |
| 3 | Prix prédits 65, 148, 82 par ŷ = 74·x + 4 | ames-surface | recalcul `erreurs_maisons([2, 267, 171], 74, 4)` : identique |
| 3 | 25 ≈ 3,5 × 7 ; 625 ≈ 13 × 49 | (calcul) | 25/7 = 3,57 ; 625/49 = 12,8 |
| 3 | Cours du 27 octobre 2026 : 1 $ = 588,30 FCFA | bceao-dollar | page BCEAO lue le 2026-11-14 : elle n'affiche que le cours du jour (13 novembre 2026, 593,52) ; le cours du 27 octobre repose sur l'extrait lu le 2026-10-30 |
| 3 | Le carré retire le signe ; seul l'écart compte | mlcc-sans-signe, mlcc-signe, mlcc-distance | MLCC Loss, mot pour mot |
| 3 | Le carré grossit les grosses erreurs | mlcc-carre-grand, d2l-carre | MLCC Loss et D2L 3.1, mot pour mot |
| 3 | Un point très éloigné peut tirer la droite | mlcc-aberrant, d2l-anomalies | MLCC Loss (« MSE moves the model more toward the outliers, while MAE doesn't ») et D2L 3.1, mot pour mot |
| 4 | J = moyenne des carrés des erreurs (MSE) | mlcc-mse, d2l-moyenne | MLCC Loss (formule 1/N Σ (actual − predicted)²) ; D2L 3.1 (avec un facteur ½ sans effet sur le creux) |
| 4 | La plus courante en régression, pas la seule | d2l-regression, mlcc-choix | D2L 3.1 et MLCC Loss, mot pour mot |
| 4 | Plus J est petit, mieux la droite suit les données | d2l-zero | D2L 3.1, mot pour mot |
| 4 | En statistique, l'erreur s'écrit souvent y − ŷ | nist-residu | NIST 4.4.4 : e_i = y_i − f(x_i ; β̂) |
| 5 | Ventes d'Ames de 2006 à 2010 | ames-ventes | De Cock (2011), PDF lu le 2026-11-14 : « the sale of individual residential property in Ames, Iowa from 2006 to 2010. The data set contains 2930 observations » ; calcul sur 2 925 ventes, les 5 de plus de 4 000 pi² écartées comme l'auteur le recommande (« I would recommend removing any houses with more than 4000 square feet ») |
| 5 | J(74, 4) = 1 030 ; J(40, 4) = 3 433, plus de trois fois plus | ames-*, bceao-dollar | recalcul `cout_ames` : 1 030 et 3 433 ; rapport 3,33 |
| 5 | J s'exprime en millions de FCFA au carré | (unités du calcul) | `calculs/cout.py`, docstring et formule |
| 6 | Avec une droite et la MSE, J(a) forme un U | d2l-minimiser (+ D2) | parabole exacte (`cout_selon_a`) ; D2L « Analytic Solution » : un seul point critique, le minimum |
| 6 | Creux en a ≈ 74 quand b = 4 | ames-ventes | recalcul : creux exact 73,6, arrondi 74 ; J(73) = 1 031, J(74) = 1 030, J(75) = 1 034 |
| 6 | Entraîner, c'est chercher le creux pour a et b | d2l-minimiser | D2L 3.1, mot pour mot ; droite des moindres carrés (a, b) = (74, 4) sur 2 925 ventes |
| Post | Une erreur de 25 pèse autant que 625 erreurs de 1 au carré, 25 en valeur absolue | (calcul) | 25² = 625 |
| Post | La régression prédit un nombre | d2l-regression-nombre | D2L 3.1, mot pour mot |
| Post | La MSE, la plus courante en régression | d2l-regression, mlcc-mse | D2L 3.1, MLCC Loss |
| Post | Elle pousse à éviter les grands écarts, mais une anomalie la tire | d2l-anomalies, mlcc-aberrant | D2L 3.1 (« encourages the model to avoid large errors it can also lead to excessive sensitivity to anomalous data ») |
| Post | La MAE, moyenne des erreurs sans signe, se laisse bien moins tirer | mlcc-mae, mlcc-aberrant | MLCC Loss, mot pour mot |
| Post | Le choix dépend des données et du coût réel d'une erreur | mlcc-choix | MLCC Loss (« can depend on the dataset and the way you want to handle certain predictions ») |

Fiche : pas de section « à ne pas écrire » ; épisode suivant annoncé page 7, « Nº 06 · La pente d'une courbe :
la dérivée » avec la transition de la fiche : conforme. Fin du post en question ; sur les fins de 01 à 07, deux
demandes au lecteur sur cinq épisodes consécutifs au plus (02 et 05), jamais deux de suite : conforme. Aucun
tiret long, aucune citation entre guillemets dans les textes publiés.

Images : aucune image réelle dans l'épisode (pas de dossier `assets/images/candidats/05/`) ; la couverture et
la fin utilisent l'illustration de la série. Rien à vérifier.

À l'œil (planche et pages 2 à 6) : lecture claire. Page 4 : la dernière ligne du tableau des symboles est
serrée contre le pied (29 px de vide), lisible. Page 5 : les droites partent d'un point marqué à l'origine
alors que b = 4 ; à l'échelle du schéma l'écart est invisible et les axes n'ont pas de graduation, donc rien
de trompeur. Page 2 : le nuage est un schéma d'illustration (axes génériques x et y), sans prétention d'être
les ventes d'Ames.

## Validation scientifique

**Page 2 (ouverture)**
- Hypothèse : une prédiction numérique et une valeur réelle par exemple (régression) ; signe ŷ − y par convention.
- Domaine : dit (« Pour chaque exemple, la droite prédit ŷ »).
- Contre-exemple : en statistique, résidu = y − ŷ (NIST) ; traité page 4, voir D1.
- Raccourci : nuage d'illustration ; « longueur du pointillé » = écart vertical, ce que montre le schéma.

**Page 3 (mécanisme)**
- Hypothèse : erreurs en millions de FCFA, comparées en rapport (indépendant de l'unité).
- Domaine : dit (« Droite de l'épisode 04 », trois maisons nommées).
- Contre-exemple : une erreur inférieure à 1 rapetisse au carré (extrait `mlcc-carre-petit`) ; non contradictoire,
  la page parle des grosses erreurs et compare des rapports. Une erreur nulle reste nulle ; « positive » au sens
  français (≥ 0) reste exact.
- Raccourci : « tirer toute la droite » vaut pour la MSE ; dit dans le post (la MAE se laisse moins tirer).

**Page 4 (formule)**
- Hypothèse : J = MSE ; d'autres coûts existent.
- Domaine : dit (« ici, l'erreur quadratique moyenne », « pas la seule »).
- Contre-exemple : la MAE, ou le facteur ½ de D2L ; ils ne changent pas l'idée, le facteur ½ ne déplace pas le creux.
- Raccourci : « mieux la droite suit les données » s'entend des données de calcul, pas de nouvelles maisons ;
  la généralisation n'est pas encore introduite, raccourci acceptable à ce stade.

**Page 5 (comparaison)**
- Hypothèse : b = 4 fixé, droites comparées sur les mêmes 2 925 ventes.
- Domaine : dit (« Gardons b = 4 », « ventes d'Ames de 2006 à 2010 »).
- Contre-exemple : sur un autre jeu de ventes, l'ordre pourrait changer ; la page précise le jeu.
- Raccourci : 5 ventes de plus de 4 000 pi² écartées (recommandation de l'auteur) sans le dire ; impact
  négligeable, la page ne dit pas « toutes ».

**Page 6 (mécanisme)**
- Hypothèse : modèle linéaire et MSE, b fixé ; J est alors du second degré en a.
- Domaine : dit (« Avec une droite et la MSE », « quand b = 4, sur ces ventes d'Ames »).
- Contre-exemple : avec un autre modèle (réseau de neurones) ou un autre coût, J n'est pas un U ; exclu par la
  phrase. Source du creux unique : voir D2.
- Raccourci : « a ≈ 74 » pour un creux exact à 73,6 ; signalé par « ≈ ».

**Page 7 (fin)**
- Hypothèse : celles des pages 2 à 6, rien de nouveau.
- Domaine : « La fonction de coût J, la moyenne des carrés » restreint bien à la MSE.
- Contre-exemple : convention de signe du résidu, voir D1.
- Raccourci : aucun nouveau.

**Texte du post**
- Hypothèse : régression, erreurs comparées sur une même unité ; comparaison MSE et MAE.
- Domaine : dit (« En régression, c'est-à-dire pour prédire un nombre »).
- Contre-exemple : « 625 erreurs de 1 » ne vaut qu'avec des erreurs de 1 exactement ; c'est le calcul affiché.
- Raccourci : « C'est utile quand un grand écart coûte vraiment cher » est une lecture de `mlcc-choix` et de
  `d2l-anomalies` (« encourages the model to avoid large errors »), formulée sans absolu ; acceptable.

## À trancher par l'utilisateur (2026-11-14, réécriture pour la compréhension)

Trois passages de réécriture faits, la note reste sous 8,5. L'épisode n'est donc pas republié : `publier/05/` est inchangé et date d'avant la réécriture.

| Passage | Carrousel | Post |
| --- | --- | --- |
| Avant (note de départ) | 7,75 | 7,6 |
| 1 | 7,75 | 7,62 (noté sur l'ancien `publier/05/texte.txt`, pas sur le post réécrit) |
| 2 | 7,92 | 7,88 |
| 3 | 8,08 | 8,0 |

Les changements de chaque passage sont dans `sortie/05/corrections.md` ; les derniers blocages, avec leurs propositions, sont dans `sortie/05/comprehension.yaml`.

Ce qui bloque, d'après le lecteur débutant :
- La page 4 est très chargée : $J$, la fonction de coût, la MSE, « quadratique », Σ, l'indice $i$ et la convention $y$ − $ŷ$.
- La page 5 change de données (trois maisons, puis les ventes d'Ames) et donne les valeurs $J$ = 1 030 et 3 433 sans repère pour les juger.
- L'accroche du post : « 25 millions » sans unité.

Les propositions restantes se heurtent à des limites que l'agent ne peut pas lever seul :
- **Mots et place** : les pages 3 à 6 sont à 55 mots ou presque, et les pages 4 et 5 sont pleines en hauteur.
- **Nuances à garder** : cours BCEAO daté (C1), « pas la seule », « ces ventes d'Ames », « pour $a$ et $b$ ensemble », droite de l'épisode 04.
- **Contrôle des nombres** : le calcul d'exemple 9 + 49 + 625, divisé par 3, puis 228, ne peut pas être justifié par `calculs/` sur une page sans visuel.

Options :
- **A**, recommandée : alléger la page 4. La convention $y$ − $ŷ$ passerait dans le texte du post ou dans le premier commentaire, et l'exemple chiffré entrerait à sa place. Cela touche D1 de la relecture.
- **B** : scinder l'épisode en deux pages Formule, ce qui demande un changement de l'architecture du carrousel.
- **C** : accepter l'épisode à 8,0 / 8,1, en dérogeant à la règle du 2026-11-12.

Réponse attendue : oui / non / autre.

La relecture ci-dessus porte sur la version d'après le premier passage. Les passages 2 et 3 n'ont changé que la façon de dire, pas le fond (la seule nouvelle affirmation, la régression « pour prédire un nombre », vient de l'extrait d2l-regression-nombre). Le relecteur ne les a pas revus.
