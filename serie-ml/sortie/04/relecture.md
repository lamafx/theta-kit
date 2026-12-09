# Relecture · Nº 04 · Modèle et paramètres

Relecture du 2026-11-14, deuxième de la journée, sur `contenu/04.yaml` après le passage de compréhension
« carrousel 8,6 / post 7,62 » (texte du post surtout, retouches des pages 2, 3 et 4). La décision D1 de la relecture
précédente (critère « sur l'ensemble des maisons vendues, l'écart global… », pages 4 et 5) est validée et appliquée :
elle n'est pas reproposée. Les décisions D2 à D5 de la relecture précédente n'ont pas reçu de réponse : elles sont
reprises ci-dessous sous le même numéro, mises à jour ; la seule décision nouvelle est D6.

Sources relues aujourd'hui sur le web :

- Google, Machine Learning Crash Course, « Linear regression »,
  https://developers.google.com/machine-learning/crash-course/linear-regression : les extraits `mlcc-droite`,
  `mlcc-ordonnee`, `mlcc-relation`, `mlcc-parametre`, `mlcc-entrainement`, `mlcc-equation` et `mlcc-ligne` y sont
  présents mot pour mot. `mlcc-minimiser` (partie dépliable) a été vu dans le code de la page lors de la relecture
  précédente, ce matin.
- Google, « Machine Learning Glossary », https://developers.google.com/machine-learning/glossary : entrées
  « parameter » et « hyperparameter » lues.
- Data 100, « Ordinary Least Squares », https://ds100.org/fa23-course-notes/ols/ols.html : extrait `ds100-theta`
  présent mot pour mot.
- De Cock (2011) et le fichier AmesHousing.txt, BCEAO : relus et recomptés ce matin (relecture précédente), rien n'a
  changé dans les chiffres de l'épisode (2 925 ventes, a = 73,6 et b = 3,98 avant arrondi, cours du 27 octobre 2026
  à 588,30 FCFA le dollar, extrait `bceao-dollar`).

## Mises en conformité (appliquées automatiquement)

Aucune. Les trois mises en conformité du matin (C1 cours BCEAO daté, C2 années des ventes, C3 « comme tout résumé »
retiré) sont toujours en place dans le texte du post ; pas de tiret long, pas de formule absolue non sourcée, pas de
citation entre guillemets dans les pages ni dans le post.

## Décisions de l'utilisateur

**D6 · Post, `linkedin.texte`, dernière phrase : la fin redevient une question, comme celle du Nº 05 (nouveau).**
- Constat : le passage de compréhension a mis la question « Que fait chaque nombre à la droite ? La réponse est dans
  les pages. » en dernière phrase. Or le post du Nº 05 finit aussi par une question au lecteur (« Dans votre métier,
  une grosse erreur coûte-t-elle plus que plusieurs petites ? ») et celui du Nº 02 par un mini-exercice. Si la
  question du Nº 04 compte comme une demande au lecteur, la règle est enfreinte deux fois : deux épisodes consécutifs
  (04 et 05), et trois demandes sur les cinq épisodes 01 à 05 (02, 04, 05). Fins actuelles : 01 synthèse, 02
  mini-exercice, 03 transition, 04 question, 05 question, 06 synthèse.
- Source vérifiée : règle de l'auteur du 2026-11-06, `theta-post/CLAUDE.md`, section 9 : « Une demande au lecteur
  (question, défi, exercice, invitation, sondage) ne revient pas sur deux épisodes consécutifs, et au plus deux fois
  sur cinq épisodes consécutifs. » ; même règle dans `CLAUDE.md`, « Règles éditoriales Théta ».
- Correction proposée :
  - Avant : « Que fait chaque nombre à la droite ? La réponse est dans les pages. »
  - Après : « Ce que chaque nombre fait à la droite, les pages le montrent. »
    (12 → 11 mots ; le post reste sous 220 ; l'ordre voulu par le passage de compréhension est gardé : synthèse, puis
    renvoi aux pages, qui devient une transition et non plus une question.)
- Option recommandée : celle-ci ; elle garde l'enchaînement vers les pages sans poser de question. Autres options :
  (a) revenir à l'ordre du matin, la synthèse en dernier (« …La réponse est dans les pages. / Ce modèle ne garde aucune
  vente, seulement un résumé, qui laisse des détails de côté. », « donc » retiré) ; (b) garder la question ici et
  changer la fin du Nº 05, en cours de réécriture lui aussi.
- Décision : oui / non / autre

**D2 · Post, `linkedin.texte`, paragraphe « Des modèles bien plus complexes… » : affirmation toujours sans extrait (reprise, mise à jour).**
- Constat : la phrase est devenue « Des modèles bien plus complexes se lisent pareil : une forme choisie d'avance, des
  paramètres appris, souvent bien plus nombreux. » ; « souvent » proposé en D2 y est déjà, et « réseau de neurones »
  a disparu. Reste qu'aucun extrait de `sources/04/extraits.yaml` n'appuie l'idée que d'autres modèles ont, eux
  aussi, des paramètres appris pendant l'entraînement.
- Source vérifiée : Google, « Machine Learning Glossary », https://developers.google.com/machine-learning/glossary,
  entrée « parameter » : « The weights and biases that a model learns during training. » ; et « In contrast,
  hyperparameters are the values that you (or a hyperparameter tuning service) supply to the model. » Référence déjà
  dans la fiche.
- Correction proposée :
  - Texte du post : aucun changement (avant = après).
  - Ajouter à `sources/04/extraits.yaml` l'extrait `mlcc-glossaire-parametre` : référence et `lu_sur`
    https://developers.google.com/machine-learning/glossary#parameter, `lu_le` 2026-11-14, extrait « The weights and
    biases that a model learns during training. », appuie « Post : d'autres modèles, plus complexes, ont eux aussi
    des paramètres appris pendant l'entraînement. »
- Option recommandée : celle-ci ; la phrase du post est juste et prudente (« des modèles », « souvent »), il ne lui
  manque que son extrait. Autre option : retirer le paragraphe (environ 20 mots libérés).
- Décision : oui / non / autre

**D3 · Page 1 (couverture) : le coude du robot recouvre le titre (reprise, inchangée).**
- Constat : l'articulation orange du bras se pose sur le haut du « g » et du « l » de « réglages » ; le mot reste
  lisible. Constat refait sur `sortie/04/planche.png`.
- Source vérifiée : rendu `sortie/04/planche.png` (page-01).
- Correction proposée : aucune dans `contenu/04.yaml` (robot et position viennent du gabarit de couverture). Avant :
  bras posé sur le titre ; après : bras arrêté au-dessus de la ligne du titre, en session de design (à noter dans
  `AMBIGUITES.md`).
- Option recommandée : le noter pour la prochaine session de design et publier ainsi ; autre option : couverture
  classique (`visuel_classique`), sans robot.
- Décision : oui / non / autre

**D4 · Page 2, `visuel` : l'étiquette « $a$ = 74 : l'inclinaison » touche le pointillé vertical de x = 1,5 (reprise, inchangée).**
- Constat : `triangle: 0.4` n'a pas changé ; sur la planche, l'étiquette commence toujours au droit du pointillé qui
  descend du point (150 m²).
- Source vérifiée : rendu `sortie/04/planche.png` (page-02).
- Correction proposée : avant `triangle: 0.4` ; après `triangle: 0.6` (étiquette à droite du pointillé ; aucun texte
  changé ; vérifier sur le rendu qu'elle ne touche pas « $ŷ = a·x + b$ »).
- Option recommandée : celle-ci, un paramètre seul. Autre option : `triangle: 0.1`, à vérifier sur le rendu.
- Décision : oui / non / autre

**D5 · Page 3, schéma de droite : l'étiquette « $b$ change » est posée sur la droite bleue (reprise, inchangée).**
- Constat : la droite décalée passe sous « change » ; gêne moindre pour « $a$ change » contre la flèche de gauche.
- Source vérifiée : rendu `sortie/04/planche.png` (page-03).
- Correction proposée : aucune dans `contenu/04.yaml` (place fixée par `bibliotheque/courbe.py`) ; avant : étiquette
  sur la droite ; après : au-dessus, en session de design.
- Option recommandée : publier ainsi et le noter dans `AMBIGUITES.md` ; autre option : retirer `b` de `textes` du cas
  « $b$ change » (la légende « $b$ change » est déjà au-dessus du schéma).
- Décision : oui / non / autre

## Contrôles automatiques (serie verifier)

Résultat : aucune erreur bloquante, 2 avertissement(s).

- page 2 (ouverture) : 31 mots, proche de la limite de 32
- page 4 (formule) : 53 mots, proche de la limite de 55

## Affirmations et sources

| Page | Affirmation | Extrait | Vérifiée sur |
| --- | --- | --- | --- |
| 2 | Prédire le prix d'une maison est une régression (rappel) | mlcc-glossaire-regression | MLCC Glossary (relue le 2026-10-31 ; inchangée) |
| 2 | La régression linéaire prédit le prix par une droite, selon la seule surface | mlcc-relation, mlcc-ligne | MLCC « Linear regression », lu aujourd'hui |
| 2 | Le chapeau de ŷ marque une prédiction | glossaire de la série (terme « prédiction ŷ », fiche 04) | Notation, Data 100 (« Our predicted value of y, ŷ ») |
| 2 | a règle l'inclinaison, b la hauteur de départ | mlcc-droite, mlcc-ordonnee | MLCC (« m is the slope of the line. », « b is the y-intercept. ») |
| 2 | a = 74, b = 4 ; 150 m² donne ŷ = 115 | calculs/ames.py, ames-surface, ames-prix, bceao-dollar | Recalcul du matin : 73,6 et 3,98 ; 74 × 1,5 + 4 = 115 |
| 3 | Changer a fait tourner la droite autour du point où elle croise l'axe vertical ; changer b la décale sans la tourner | mlcc-droite, mlcc-ordonnee | Propriété de ŷ = a·x + b (en x = 0, ŷ = b) ; MLCC |
| 3 | Ventes d'Ames, ville des États-Unis, 2006 à 2010 ; 100 m² de plus ajoutent 74 millions de FCFA | ames-ventes, ames-4000, ames-fichier, calculs/ames.py, bceao-dollar | De Cock (2011) ; recalcul du matin ; cours daté dans le post |
| 4 | La forme est choisie d'avance, le modèle ajuste ensuite a et b aux exemples | mlcc-equation, mlcc-minimiser | MLCC « Linear regression », lu aujourd'hui |
| 4 | a et b sont les paramètres, ce que le modèle apprend des exemples, calculés pendant l'entraînement | mlcc-parametre, mlcc-entrainement | MLCC (« Bias is a parameter of the model and is calculated during training. ») |
| 4 | Entraîner, c'est trouver les paramètres qui donnent le meilleur modèle (panneau, sans guillemets de citation) | mlcc-entrainement | MLCC (« the model calculates the weight and bias that produce the best model ») |
| 4 | Paramètres souvent regroupés sous θ | ds100-theta | Data 100, lu aujourd'hui |
| 4, 5 | Critère : écart global sur l'ensemble des ventes, le plus petit possible | mlcc-minimiser | D1 validée ; MLCC « Linear regression: Loss » (relecture du matin) |
| post | 2 925 ventes (2006 à 2010) ; deux nombres retenus, 74 et 4 | ames-ventes, ames-4000, calculs/ames.py | De Cock (2011) ; recalcul (arrondis de 73,6 et 3,98) |
| post | Forme choisie d'avance ; paramètres appris pendant l'entraînement, phase où le modèle étudie les exemples | mlcc-equation, mlcc-parametre, mlcc-entrainement | MLCC, lu aujourd'hui |
| post | 100 m² de plus ajoutent 74 millions de francs CFA, converti au cours BCEAO du 27 octobre 2026 | calculs/ames.py, bceao-dollar | Extrait du 2026-10-30 (la page BCEAO n'affiche que le dernier cours) |
| post | 4 est le prix prédit pour 0 m², surface d'aucune maison | mlcc-ordonnee | MLCC ; plus petite surface du fichier : 334 pieds carrés |
| post | Des modèles plus complexes : forme choisie d'avance, paramètres appris, souvent plus nombreux | aucun | Glossary « parameter » et « hyperparameter », lu aujourd'hui ; voir D2 |
| post | Le modèle ne garde aucune vente, seulement un résumé | calculs/ames.py | Le modèle tient dans a et b |

## Validation scientifique

- **Page 2.** Hypothèse : le prix suit à peu près une droite de la surface, une seule entrée. Domaine : dit (« sa
  seule surface »), ventes d'Ames 2006 à 2010. Contre-exemple : à 0 m², 4 millions de FCFA, prix d'aucune maison (dit
  dans le post). Raccourci : réglages arrondis (dit dans la description du schéma).
- **Page 3.** Hypothèse : ŷ = a·x + b, axe vertical en x = 0. Domaine : évident (droite de départ en gris).
  Contre-exemple : aucun ; « le point où elle croise l'axe vertical » est juste tant que l'axe est en x = 0, ce qui est
  le cas des deux schémas. Raccourci : schémas sans valeurs, assumé.
- **Page 4.** Hypothèse : forme fixée avant l'entraînement ; critère d'ensemble (D1 appliquée). Domaine : dit.
  Contre-exemple : celui du matin (trois maisons de 213 m² à des prix différents) est désormais couvert par
  « l'écart global ». Raccourci : « l'écart » sans dire comment on le mesure, annoncé (Nº 05).
- **Page 5.** Hypothèse et domaine : ceux des pages 2 à 4, rien de nouveau. Contre-exemple : aucun. Raccourci :
  « les réglages » pour les paramètres, termes introduits en pages 2 et 4. Épisode suivant affiché (Nº 05, « Pour
  régler, il faut d'abord mesurer l'erreur. ») conforme à la fiche.
- **Post.** Hypothèse : ventes de plus de 4 000 pieds carrés écartées (2 930 → 2 925), non dit, sans effet sur ce qui
  est affirmé. Domaine : Ames, 2006 à 2010 ; FCFA au cours du 27 octobre 2026, sans correction de l'inflation
  (décision A44). Contre-exemple : des modèles qui gardent les exemples eux-mêmes existent, mais le post dit
  « des modèles », pas « tous » (D2). Raccourci : « 74 et 4 » sont les valeurs arrondies de 73,6 et 3,98, et « une
  droite tracée au plus près » ne nomme pas les moindres carrés ; les deux sont assumés. Fin de post : voir D6.

Relecture écrite : sortie/04/relecture.md (0 mises en conformité, 5 décisions).

## À trancher par l'utilisateur (compréhension, 2026-11-14)

Trois passages de réécriture faits (détail avant / après dans `sortie/04/corrections.md`) ; la note reste sous 8,5 :
l'épisode n'est ni généré ni publié (`serie publier 4` non lancé, `publier/04/` reste l'ancienne version).

| Lecture du lecteur débutant | Carrousel | Post |
| --- | ---: | ---: |
| Avant ce travail | 8,6 | 7,62 |
| Après passage 1 (post lu sur `publier/04/texte.txt` périmé, note du post sans valeur) | 8,42 | 7,88 |
| Après passage 2 | 8,25 | 8,0 |
| Après passage 3 | 8,25 | 8,38 |

- Le carrousel était au-dessus du seuil avant toute retouche (8,6) ; les retouches simples des pages 2, 3 et 4 ne l'ont
  pas fait monter (notes du lecteur variables d'une lecture à l'autre). Option : revenir aux textes des pages 2, 3 et 4
  d'avant le passage 1, ou garder la version actuelle.
- Blocage le plus cité, trois fois : page 4, ligne 03 et page 5, point 03 (« critère », « écart global ») ; le texte est
  celui de D1, validé par l'utilisateur, donc non modifié. Le lecteur propose « les prix prédits sont en tout le plus
  près possible des vrais prix », avec un exemple chiffré (à sourcer dans `calculs/`).
- Post : il reste le paragraphe sur les modèles plus complexes (critère « fil », 8), lié à D2. Le retirer (autre option
  de D2) libérerait une vingtaine de mots et supprimerait ce blocage.
- D6 (fin du post en question, après le Nº 05 qui finit aussi par une question) reste ouverte.
