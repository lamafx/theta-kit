# Corrections de l'épisode 07

## Production (contrôles automatiques et rendu)

- Page 4 (exemple) : « 58 mots (titre et texte), 55 au plus ». Avant : « … Donc $∇J$ = (2$a$ ; 6$b$). Aux points de la carte : » et conclusion « En (1 ; 1), $∇J$ = (2 ; 6) : la flèche monte surtout selon $b$, où le coût est trois fois plus courbé. En (0 ; 0), $∇J$ = (0 ; 0). » Après : « … Donc $∇J$ = (2$a$ ; 6$b$), ici aux points de la carte. » et « En (1 ; 1), $∇J$ = (2 ; 6) : la flèche de la carte. Au fond, en (0 ; 0), $∇J$ = (0 ; 0). » La phrase sur la courbure, non sourcée et appuyée sur un terme non introduit, est retirée ; aucune nuance sourcée retirée.
- Page 3 (mécanisme) : « extrait dlb-sans-direction absent ». Ajout de l'extrait DLB ch. 4 « When f′(x) = 0, the derivative provides no information about which direction to move. » dans sources/07/extraits.yaml.
- Page 5 (fin) : « mots absents des pages (autre ; rappor) ». Avant : « La dérivée partielle : la pente de $J$ selon un seul réglage, l'autre fixé. » et « Dans quelle direction pointe $∇J$ par rapport à une ligne de niveau ? » Après : « Bougeons $a$ seul, $b$ fixé : la pente de $J$ est la dérivée partielle. » et « Sur la carte, que fait $∇J$ face à une ligne de niveau ? »
- Page 2 (rendu) : le schéma Flux coupait « Coût J(a, b) » en deux boîtes (virgule lue par YAML). Étapes mises entre guillemets.
- Pages 2 et 4 (vérification complète) : « ∂ dessiné en partie par une police du système (Times New Roman) » et, page 4, « police de 16,28 px sous le minimum de 22 px » (fractions ${∂J}/{∂a}$ dans les titres de colonnes). Avant : « la dérivée partielle ${∂J}/{∂a}$ » ; colonnes « ${∂J}/{∂a}$ = 2$a$ », « ${∂J}/{∂b}$ = 6$b$ ». Après : « la dérivée partielle selon $a$ » ; colonnes « Selon $a$ : 2$a$ », « Selon $b$ : 6$b$ ». La notation ∂ n'est pas affichée (police embarquée sans ∂, AMBIGUITES A57).
- Page 2 (vérification complète) : « page trop vide : 423 px ». Avant : un schéma Flux d'une ligne. Après : trois lignes (dérivée partielle selon a, selon b, rangées dans un vecteur). Ouverture ramenée à 32 mots : « De même pour $b$ » devient « Idem pour $b$ ».
- Page 4 (vérification complète) : « page trop vide : 435 px ». Ajout, sous le tableau, de la carte Niveaux (cadre 920 × 300) avec les valeurs de ∇J aux points du tableau.
- Page 4 (rendu) : l'étiquette « ∇J = (2 ; 6) » chevauchait « réglage b » : décalage [14, 8] puis [-205, 8]. « 3 × 2$b$ = 6$b$ » se coupait après « 3 » : « 3 fois 2$b$, soit 6$b$ » (le 3 reste en fin de ligne, voir D3 de la relecture).

## Mises en conformité de la relecture (sortie/07/relecture.md)

- C1 · Page 3, `texte`. Avant : « En chaque point, $∇J$ est perpendiculaire à la ligne de niveau et pointe vers la montée la plus raide. » Après : « Hors du centre, $∇J$ est perpendiculaire à la ligne de niveau et pointe vers la montée la plus raide. »

## Réécriture du texte du post (2026-11-05, A63)

Demande de l'utilisateur : réécrire le post selon `theta-post/`, textes validés le 2026-11-05. Pages du carrousel inchangées.

- Avant : bloc `linkedin` en quatre parties (commit d57f104).
- Après : bloc `linkedin` en `texte` libre ; rapport dans `theta-post/episodes/brouillons/07_le-gradient_v1.md`.

## Validation du 2026-11-06

Épisode relu et validé par l'utilisateur, qui a demandé le passage à « relu » et l'enregistrement de la relecture. Le sous-agent `relecteur` n'a pas été repassé sur le texte du post réécrit ; `sortie/07/relecture.md` reste le rapport précédent et ses décisions D n'ont pas été arbitrées une à une.

## Compréhension, passage 1 (2026-11-14)

Lecteur débutant : carrousel 7,4, post 6,0 (`sortie/07/comprehension.yaml`). Propositions appliquées, resserrées pour tenir dans les limites de mots (32 sur l'ouverture, 55 par page, 220 pour le post).

- Page 2, `texte` (compréhension). Avant : « Bougeons $a$ seul, $b$ fixé : la pente de $J$ est la dérivée partielle selon $a$. Idem pour $b$. Rangées dans un vecteur, ces pentes forment le gradient $∇J$. » Après : « Quand seul $a$ bouge, la pente de $J$ est la dérivée partielle selon $a$ ; de même pour $b$. Ces pentes, en liste, forment un vecteur : le gradient $∇J$. »
- Page 3, `texte` (compréhension). Avant : « Prenons un coût simple, choisi pour l'exemple : $J$ = $a$² + 3$b$². Sur la carte des réglages, les lignes de niveau relient les points de même coût. Hors du centre, $∇J$ est perpendiculaire… » Après : « Prenons pour exemple le coût $J$ = $a$² + 3$b$². Vu d'en haut, son creux devient une carte : chaque ligne de niveau relie les points de même coût. Hors du centre, la flèche $∇J$ est perpendiculaire… » (condition C1 « Hors du centre » gardée).
- Page 4, `texte` (compréhension). Avant : « Pour $J$ = $a$² + 3$b$², on dérive en $a$, $b$ fixé : 2$a$. Puis en $b$, $a$ fixé : 3 fois 2$b$, soit 6$b$. Donc $∇J$ = (2$a$ ; 6$b$), ici aux points de la carte. » Après : « Pour $J$ = $a$² + 3$b$², si seul $a$ bouge, 3$b$² ne change pas : sa pente est nulle, celle de $a$² vaut 2$a$. Si seul $b$ bouge, celle de 3$b$² vaut 3 fois 2$b$ : 6$b$. » (extrait d2l-constante : la pente d'une constante est nulle).
- Page 4, `conclusion` (compréhension). Avant : « En (1 ; 1), $∇J$ = (2 ; 6) : la flèche de la carte. Au fond, en (0 ; 0), $∇J$ = (0 ; 0). » Après : « $∇J$ = (2$a$ ; 6$b$) : en (1 ; 1), la flèche va de 2 selon $a$ pour 6 selon $b$. » Le gradient nul au fond reste dit par l'encadré de la page 3, la dernière ligne du tableau et l'étiquette de la carte : aucune nuance retirée.
- Page 5, points 1 et 2 : repris des nouvelles phrases de la page 2 (« Quand seul $a$ bouge… », « Ces pentes, en liste, forment un vecteur : le gradient $∇J$. »).
- Page 5, `verification` (compréhension). Avant : « Sur la carte, que fait $∇J$ face à une ligne de niveau ? » Après : « Sur la carte, quel angle fait $∇J$ avec une ligne de niveau, et vers où pointe-t-il ? »
- Texte du post (compréhension), pour un lecteur qui n'a vu aucun épisode. Avant : accroche « Le gradient ne pointe pas vers le minimum. / Même son opposé n'y mène pas forcément tout droit. », exemple « Prenons J = a² + 3b², au point (1 ; 1). … », « paramètres », « le but ». Après : accroche « Un modèle apprend en ajustant ses réglages pour faire moins d'erreurs. / Le gradient, une flèche, montre où l'erreur monte le plus vite. / Aller à l'opposé ne mène pas forcément tout droit au meilleur réglage. » ; a, b et le coût J présentés en mots (« qui mesure l'erreur »), meilleur réglage et point de départ dits en clair, (2 ; 6) lu comme deux pentes ; « paramètres » devient « réglages », « le but » devient « le meilleur réglage » ; paragraphes resserrés pour rester sous 220 mots. Extraits : d2l-optimisation, dlb-montee.

## Compréhension, passage 2 (2026-11-14)

Lecteur débutant : carrousel 8,33, post 8,0. Propositions appliquées, resserrées pour les limites de mots ; pas de changement de fond.

- Page 2, `rappel` (compréhension, pont vers la dérivée du Nº 06 sans dépasser 32 mots). Avant : « … Nº 06 : la pente du coût $J$ selon un seul réglage. » Après : « … Nº 06 : la dérivée, pente du coût $J$ selon un seul réglage. »
- Page 3, `texte` (compréhension). Avant : « … chaque ligne de niveau relie les points de même coût. Hors du centre, la flèche $∇J$ est perpendiculaire à la ligne de niveau et pointe vers la montée la plus raide. » Après : « … chaque ligne de niveau relie les points de même coût ; il monte vers l'extérieur. Hors du centre, $∇J$ coupe la ligne à angle droit, vers la montée la plus raide. » (extrait mit-exemple : « points radially outward » ; « Hors du centre » gardé ; « angle » est désormais sur la page, ce qui règle aussi D7.)
- Page 4, `conclusion` (compréhension). Avant : « … en (1 ; 1), la flèche va de 2 selon $a$ pour 6 selon $b$. » Après : « … en (1 ; 1), la flèche avance de 2 à droite pour 6 en haut. » (axe de $a$ horizontal, de $b$ vertical sur la carte).
- Page 5, point 3 : « est perpendiculaire à la ligne de niveau » devient « coupe la ligne de niveau à angle droit » (mots de la page 3).
- Post, ligne 3. Avant : « Aller à l'opposé ne mène pas forcément tout droit au meilleur réglage. » Après : « Pour réduire l'erreur, on part à l'inverse, mais pas forcément tout droit vers le meilleur réglage. »
- Post, paragraphe 3. Avant : « … autant l'un que l'autre : direction (−1 ; −1). … La flèche opposée, (−2 ; −6), baisse donc b trois fois plus que a et s'écarte d'environ 27 degrés de la ligne droite. » Après : « … autant l'un que l'autre. … En sens contraire, (−2 ; −6), la flèche baisse b trois fois plus que a. Elle s'écarte ainsi d'environ 27 degrés du chemin direct. » ; « Plaçons-nous en » devient « Partons de ».
- Post, paragraphe 4. Avant : « La flèche ne se trompe pas : elle ignore le meilleur réglage et dit seulement quel réglage pèse le plus sur le coût, ici. » Après : « La flèche n'est pas fausse pour autant : elle ignore où est le meilleur réglage, elle montre seulement où l'erreur monte le plus vite, là où l'on est. » (extrait dlb-montee ; répond aussi à D5 de la relecture).
- Post, paragraphe 5. Avant : « C'est tout l'intérêt du gradient : avec plusieurs réglages, une seule pente ne suffit plus, il faut savoir combien chacun pèse sur le coût. » Après : « Avec plusieurs réglages, une seule pente ne suffit plus : le gradient dit combien chacun pèse sur le coût. »
- Non appliquée : page 2, « (partielle : un seul réglage bouge) » ; l'ouverture est déjà à 32 mots, le pont passe par le rappel.

## Compréhension, passage 3 (2026-11-14)

Lecteur débutant : carrousel 8,33, post 8,5. Formulation seulement, pas de changement de fond.

- Page 2, `texte`. Avant : « Quand seul $a$ bouge, la pente de $J$ est la dérivée partielle selon $a$ ; de même pour $b$. Ces pentes, en liste, forment un vecteur : le gradient $∇J$. » Après : « Si un seul réglage bouge, la pente de $J$ est une dérivée partielle : une selon $a$, une selon $b$. En liste, elles forment un vecteur : le gradient $∇J$. » (« partielle » expliqué par la condition, dans la limite de 32 mots).
- Page 3, `texte`. Avant : « Prenons pour exemple le coût $J$ = … ; il monte vers l'extérieur. Hors du centre, $∇J$ coupe la ligne… » Après : « Prenons pour exemple $J$ = … ; le coût monte vers l'extérieur. Hors du centre, la flèche $∇J$ coupe la ligne… » (sujet de « monte » explicite).
- Page 4, `conclusion`. Avant : « … la flèche avance de 2 à droite pour 6 en haut. » Après : « … la flèche avance de 2 selon $a$ et de 6 selon $b$. »
- Page 5, points 1 et 2 repris de la page 2 (« Si un seul réglage bouge… », « En liste, les dérivées partielles forment un vecteur… »).
- Post, ligne 3. Avant : « on part à l'inverse » ; après : « on suit la flèche à l'envers ».
- Post, paragraphe 3. Avant : « la pente du coût est 2 selon a, 6 selon b. En sens contraire, (−2 ; −6), la flèche baisse b… Elle s'écarte ainsi d'environ 27 degrés… » ; après : « la pente du coût est 2 quand seul a bouge, 6 quand seul b bouge. Suivie à l'envers, (−2 ; −6), la flèche baisse b… Elle s'écarte d'environ 27 degrés… » ; « autant l'un que l'autre » devient « autant » (limite de 220 mots).
- Post, paragraphes 4 à 6. « le gradient dit combien chacun pèse sur le coût » devient « le gradient en donne une par réglage, donc l'effet de chacun sur l'erreur » ; « Si la flèche ne vise pas le meilleur réglage, comment l'atteint-on quand même ? En la recalculant à chaque petit pas. » devient « Comment atteindre alors le meilleur réglage ? En recalculant la flèche à chaque petit pas. »
