# Relecture · Nº 07 · Le gradient

Relecture de la version réécrite pour la compréhension (2026-11-14 : pages 2, 3, 4, 5 et tout le texte du post).
Aucune erreur de fond : les calculs de la page 4 et du post sont justes (J, 2a, 6b aux quatre points ; (2 ; 6) en
(1 ; 1) ; angle entre (−1 ; −1) et (−2 ; −6) : arccos(8 / √80) = 26,6 degrés). La condition « Hors du centre »
(C1 de la relecture précédente) est gardée en page 3. Aucune mise en conformité nouvelle.

Reprise des décisions précédentes : D1, D2 sont toujours valables (vus sur la planche) ; l'ancien D4 devient D3
(paramètres des cartes inchangés) ; l'ancien D5 devient D4, réduit (le PDF MIT est désormais lu mot pour mot).
L'ancien D3 (« 3 » seul en fin de ligne, page 4) est caduc : le nouveau texte coupe avant « 3 fois 2b : 6b ».

Limite de la vérification : la page officielle du DLB (deeplearningbook.org) n'est pas lisible par l'outil
(38 caractères) et la copie gitbooks lue lors de la relecture précédente répond maintenant 401. Les extraits DLB
n'ont donc pas été relus mot pour mot cette fois ; l'index de recherche confirme sur cette copie « The partial
derivative … measures how f changes as only the variable x_i increases at point x » et « In multiple dimensions,
critical points are points where every element of the gradient is equal to zero ». Chaque affirmation appuyée
par le DLB l'est aussi par D2L, MIT ou OpenStax, lus directement.

## Mises en conformité (appliquées automatiquement)

Aucune.

## Décisions de l'utilisateur

### D1 · Page 2, visuel `flux`, champ `etiquette` : les variables a et b deviennent « A » et « B » (reprise)

- **Constat** : les étiquettes sont rendues en capitales (« DÉRIVÉE PARTIELLE SELON A », « … SELON B ») ; le
  lecteur voit une variable A qui n'existe pas, alors que le texte et les cases écrivent a et b.
- **Source vérifiée** : rendu `sortie/07/planche.png` (pas de source web : point de lecture).
- **Correction proposée** :
  - avant : `etiquette: "Dérivée partielle selon a"` / `etiquette: "Dérivée partielle selon b"`
  - après : `etiquette: "Première dérivée partielle"` / `etiquette: "Deuxième dérivée partielle"`
    (les cases « a bouge, b fixé » et « b bouge, a fixé » disent déjà laquelle).
- **Option recommandée** : la correction ci-dessus, qui supprime la confusion sans toucher aux cases.
  Autre option : garder les étiquettes et demander, dans AMBIGUITES.md, que le gabarit ne mette pas en
  capitales les variables d'une étiquette (session de design, même besoin que A58 point 2 pour η).
- **Décision** : oui / non / autre

### D2 · Page 4, `tableau` : signe moins en trait d'union (« -1 », « -6 », « -4 ») (reprise)

- **Constat** : le tableau affiche toujours les nombres négatifs avec un trait d'union, alors que la carte juste
  en dessous écrit « (4 ; −6) » et « (−4 ; 0) » avec le vrai signe moins. Le format vient du rendu du tableau,
  pas de `contenu/07.yaml` ; le point est déjà noté dans AMBIGUITES A57 (point 2, « À traiter en session de
  design »).
- **Source vérifiée** : rendu `sortie/07/planche.png` (pas de source web).
- **Correction proposée** : aucune dans `contenu/07.yaml` ; rien à ajouter à AMBIGUITES.md (A57 le couvre).
- **Option recommandée** : publier tel quel, l'écart est visible mais ne fausse rien. Autre option : attendre
  la session de design qui traite A57.
- **Décision** : oui / non / autre

### D3 · Pages 3 et 4, visuel `niveaux` (carte) : étiquettes qui chevauchent les ellipses (reprise de l'ancien D4)

- **Constat** : paramètres inchangés depuis la relecture précédente ; sur la planche, la ligne de niveau
  extérieure passe sur l'étiquette « réglage a » (pages 3 et 4) et, page 3, l'étiquette « ∇J » du point
  (−2 ; 0) touche l'ellipse extérieure.
- **Source vérifiée** : rendu `sortie/07/planche.png` (pas de source web).
- **Correction proposée** (à confirmer au rendu) :
  - pages 3 et 4 : avant `domaine: [-3.4, 3.4]`, après `domaine: [-4.4, 4.4]` ;
  - page 3, point (−2 ; 0) : avant `decalage: [-14, -16]`, après `decalage: [-40, -16]`.
- **Option recommandée** : appliquer et relancer `serie rendre 07` ; revenir en arrière si le cadre déborde.
- **Décision** : oui / non / autre

### D4 · Fiche et extraits : sourcer la condition « Hors du centre » (reprise de l'ancien D5, réduite)

- **Constat** : le PDF MIT est maintenant lu mot pour mot et confirme les six extraits `mit-*`. Mais la
  condition de la page 3, « Hors du centre » (∇J non nul), n'est écrite dans aucun extrait : `mit-perpendiculaire`
  annonce la propriété sans condition.
- **Source vérifiée** : OpenStax, *Calculus Volume 3*, 4.6 « Directional Derivatives and the Gradient »,
  https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient ,
  théorème 4.14 : « If ∇f(x0,y0)≠0, then ∇f(x0,y0) is normal to the level curve of f at (x0,y0). » ;
  théorème 4.13 : « If ∇f(x0,y0)≠0, then Duf(x0,y0) is maximized when u points in the same direction as
  ∇f(x0,y0). »
- **Correction proposée** : ajouter à `banque/episodes/07-le-gradient.yaml` (références, cours)
  `- titre: OpenStax Calculus Volume 3 · 4.6 Directional Derivatives and the Gradient` /
  `url: https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient`,
  et à `sources/07/extraits.yaml` deux extraits, `openstax-normale` (théorème 4.14 ci-dessus) et
  `openstax-max` (théorème 4.13 ci-dessus), cités dans `sources:` de la page 3.
- **Option recommandée** : oui, la condition devient sourcée. Autre option : laisser la fiche telle quelle,
  la condition restant appuyée par `dlb-critique` (gradient nul au point critique) de façon indirecte.
- **Décision** : oui / non / autre

### D5 · Texte du post : « dit seulement quel réglage pèse le plus » réduit ce que donne le gradient

- **Constat** : `linkedin.texte`, 4e paragraphe : le gradient (2 ; 6) donne la pente selon chaque réglage, pas
  seulement le nom du réglage qui pèse le plus ; le paragraphe suivant le dit d'ailleurs justement (« il faut
  savoir combien chacun pèse sur le coût »).
- **Source vérifiée** : D2L 2.4 · Calculus, https://d2l.ai/chapter_preliminaries/calculus.html : « We can
  concatenate partial derivatives of a multivariate function with respect to all its variables » ; MIT OCW
  18.02SC, notes « Gradient: definition and properties » : « It will be quite useful to put these two
  derivatives together in a vector called the gradient of w. »
- **Correction proposée** :
  - avant : « La flèche ne se trompe pas : elle ignore le meilleur réglage et dit seulement quel réglage pèse le plus sur le coût, ici. »
  - après : « La flèche ne se trompe pas : elle ignore le meilleur réglage et dit seulement combien chaque réglage pèse sur le coût, ici. »
    (même nombre de mots, termes déjà employés dans le post)
- **Option recommandée** : oui, la phrase devient exacte et annonce le paragraphe suivant. Autre option :
  garder, si vous jugez que « b pèse trois fois plus » (paragraphe précédent) suffit à corriger l'impression.
- **Décision** : oui / non / autre

### D6 · Texte du post : « environ 27 degrés » ne vient pas de `calculs/`

- **Constat** : `linkedin.texte`, 3e paragraphe : le chiffre est juste (arccos(8 / √80) = 26,6 degrés, avec a et
  b sur la même échelle), mais aucune fonction de `calculs/` ne le produit ; la règle « chaque chiffre vient
  d'une fonction de `calculs/`, jamais du texte » n'est pas tenue. Le chiffre figurait déjà dans le post validé
  le 2026-11-06.
- **Source vérifiée** : calcul refait à la main ; recherche dans `calculs/` (aucune fonction d'angle entre deux
  directions, seul `couvertures.eventail` manipule des angles, pour le dessin). Pas de source web : c'est un
  calcul, pas un fait.
- **Correction proposée** :
  - avant : « … baisse donc b trois fois plus que a et s'écarte d'environ 27 degrés de la ligne droite. »
  - après : « … baisse donc b trois fois plus que a et s'écarte de la ligne droite. »
- **Option recommandée** : la correction ci-dessus, qui respecte la règle sans perte de sens (« trois fois
  plus » reste, tiré de (2 ; 6)). Autre option : garder « environ 27 degrés » et noter dans AMBIGUITES.md le
  besoin d'une fonction d'angle dans `calculs/descente_gradient.py`.
- **Décision** : oui / non / autre

### D7 · Page 5, `verification.question` : le mot « angle » n'est sur aucune page

- **Constat** : avertissement de `serie verifier` ; la question demande « quel angle », la page 3 écrit
  « perpendiculaire » et dessine le petit carré d'angle droit en (1 ; 1), sans le mot « angle ».
- **Source vérifiée** : `sortie/07/verification.md` et rendu de la planche (pas de source web).
- **Correction proposée** (si vous voulez lever l'avertissement) : page 3, `texte`,
  - avant : « Hors du centre, la flèche $∇J$ est perpendiculaire à la ligne de niveau et pointe vers la montée la plus raide. »
  - après : « Hors du centre, $∇J$ fait un angle droit avec la ligne de niveau et pointe vers la montée la plus raide. »
    (même nombre de mots, la page reste à 55 ; « perpendiculaire » reste au point 3 de la fin, à harmoniser :
    « Sur la carte, $∇J$ fait un angle droit avec la ligne de niveau et pointe vers la montée la plus raide. »)
- **Option recommandée** : garder tel quel : l'avertissement ne bloque pas, le carré d'angle droit dessiné
  répond à la question, et « la flèche » aide le débutant à relier ∇J au dessin. Autre option : la correction
  ci-dessus, à faire renoter par le lecteur débutant.
- **Décision** : oui / non / autre

## Contrôles automatiques (serie verifier)

Résultat : aucune erreur bloquante, 5 avertissement(s).

Avertissements :

- page 2 (ouverture) : 32 mots, proche de la limite de 32
- page 3 (mécanisme) : 55 mots, proche de la limite de 55
- page 4 (exemple) : 54 mots, proche de la limite de 55
- page 5 (fin) : vérifiez-vous : mots absents des pages (angle)
- texte LinkedIn : accroche : 205 caractères, LinkedIn risque de la couper avant « voir plus » (150)

| Page | Mots | Vide au-dessus du pied (px) |
| --- | ---: | ---: |
| 1 | 2 | 54 |
| 2 | 32 | 42 |
| 3 | 55 | 13 |
| 4 | 54 | 96 |
| 5 | 0 | 6 |

Seuil de remplissage : 233 px.

## Affirmations et sources

Liens lus : D2L 2.4 https://d2l.ai/chapter_preliminaries/calculus.html (lu directement) ; MIT OCW 18.02SC,
notes « Gradient: definition and properties »
https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/6d4f46e89733b7291f86a22882aa2311_MIT18_02SC_notes_18.pdf
(lu directement, mot pour mot) ; OpenStax Calculus Volume 3, 4.6 (lu directement) et 4.1
https://openstax.org/books/calculus-volume-3/pages/4-1-functions-of-several-variables (lu directement) ;
DLB ch. 4 : voir la limite en tête.

| Page | Affirmation | Extrait | Vérifiée sur |
| --- | --- | --- | --- |
| 2 | Rappel : Nº 05, une droite a deux réglages a et b ; Nº 06, la pente du coût selon un seul réglage | épisodes 05 et 06 | `contenu/05.yaml`, `contenu/06.yaml` (« La dérivée, une pente », « La pente en a = 3 ») : conforme |
| 2 | Quand seul a bouge, la pente de J est la dérivée partielle selon a ; de même pour b | d2l-partielle, dlb-partielle, mit-taux | D2L : « we can treat x_1, …, x_{i-1}, x_{i+1}, …, x_n as constants and calculate the derivative of y with respect to x_i » ; MIT : « ∂w/∂x and ∂w/∂y are the rates of change of w in the i and j directions » |
| 2 | Ces pentes, en liste, forment un vecteur : le gradient ∇J | d2l-vecteur, dlb-gradient, mit-vecteur, d2l-nabla, mit-symbole | D2L : « We can concatenate partial derivatives … » ; « When there is no ambiguity, ∇ₓf(x) is typically replaced by ∇f(x). » ; MIT : « put these two derivatives together in a vector called the gradient of w » ; « We will also use the symbol ∇w to denote the gradient. » |
| 3 | J = a² + 3b², coût pris pour exemple | aucun (choix d'exemple, dit comme tel : « Prenons pour exemple ») | sans objet ; calculs dans `calculs/descente_gradient.py` |
| 3 | Vu d'en haut, le creux devient une carte ; chaque ligne de niveau relie les points de même coût | mit-perpendiculaire (« level curves f(x, y) = c ») | MIT, phrase recopiée mot pour mot ; OpenStax 4.1 : « the set of points satisfying the equation f(x,y)=c », « completely analogous to a contour line on a topographical map » (« vu d'en haut » : image assumée) |
| 3 | Hors du centre, ∇J est perpendiculaire à la ligne de niveau | mit-perpendiculaire, mit-exemple, mit-plan | MIT : « the gradient is perpendicular to the level curves f(x, y) = c » ; « it points radially outward and hence is perpendicular to the circle » ; OpenStax 4.14 : « If ∇f(x0,y0)≠0, then ∇f(x0,y0) is normal to the level curve » (condition : D4) |
| 3 | ∇J pointe vers la montée la plus raide | dlb-plus-vite, dlb-montee | OpenStax 4.13 : « If ∇f(x0,y0)≠0, then Duf(x0,y0) is maximized when u points in the same direction as ∇f(x0,y0). » ; DLB « points directly uphill » (non relu cette fois) |
| 3 | Encadré : au fond, toutes les dérivées partielles sont nulles, ∇J = (0 ; 0) n'indique aucune direction | dlb-critique, dlb-sans-direction | DLB (index de recherche, voir en tête) ; OpenStax 4.13 : « If ∇f(x0,y0)=0, then Duf(x0,y0)=0 for any unit vector u. » |
| 3 | Valeurs de la carte : (1 ; 1) → (2 ; 6), (2 ; −1) → (4 ; −6), (−2 ; 0) vers la gauche | calcul `gradient_tableau` | recalculé (2a ; 6b) : conforme |
| 4 | Si seul a bouge, 3b² ne change pas : sa pente est nulle | d2l-constante | D2L : « for any constant C » (d/dx C = 0) |
| 4 | La pente de a² vaut 2a ; celle de 3b² vaut 3 fois 2b : 6b | d2l-puissance, d2l-multiple, d2l-somme | D2L : règle de la puissance « for n ≠ 0 », « Constant multiple rule », « Sum rule » |
| 4 | Tableau : J, 2a, 6b en (1 ; 1), (2 ; −1), (−2 ; 0), (0 ; 0) | dlb-element, calcul `gradient_tableau` | recalculé : 4, 2, 6 ; 7, 4, −6 ; 4, −4, 0 ; 0, 0, 0 : conforme |
| 4 | Conclusion : ∇J = (2a ; 6b) ; en (1 ; 1), 2 selon a pour 6 selon b | dlb-element | MIT : grad w = ⟨∂w/∂x, ∂w/∂y⟩ ; calcul conforme |
| 5 | Trois points à retenir, reprise des pages 2 et 3 ; question de vérification | mêmes extraits | rien de nouveau hors le mot « angle » (D7) ; épisode suivant Nº 08 « La descente de gradient », transition identique à la fiche |
| Post | Un modèle apprend en ajustant ses réglages pour faire moins d'erreurs | d2l-optimisation | D2L : « gradients allow us to determine how to move the parameters of a model » |
| Post | Le gradient montre où l'erreur monte le plus vite | dlb-montee | OpenStax 4.13 (ci-dessus) |
| Post | J = a² + 3b² ; meilleur réglage a = 0, b = 0 | dlb-critique ; calcul | J ≥ 0 et J = 0 seulement en (0 ; 0) : conforme |
| Post | Depuis (1 ; 1), direction tout droit (−1 ; −1) ; gradient (2 ; 6) ; opposé (−2 ; −6) ; b baisse trois fois plus que a | calcul `gradient_tableau` | conforme |
| Post | Écart d'environ 27 degrés avec la ligne droite | aucun (pas dans `calculs/`) | calcul à la main : 26,6 degrés, juste ; règle non tenue (D6) |
| Post | La flèche ignore le meilleur réglage, elle dit combien chaque réglage pèse, ici | d2l-vecteur, mit-vecteur | information locale : le gradient se calcule en un point (MIT : « we can evaluate the gradient at that point ») ; formulation : D5 |
| Post | On atteint le meilleur réglage en recalculant la flèche à chaque petit pas | d2l-optimisation, dlb-descendre | D2L : « each step of the optimization algorithms used throughout this book will require calculating the gradient » |

## Validation scientifique

**Page 2 (ouverture)**
- Hypothèse : J dérivable par rapport à chaque réglage ; deux réglages a et b.
- Domaine : le cas à deux réglages est dit ; « de même pour b ».
- Contre-exemple : aucun ; avec n réglages, n dérivées partielles (D2L), la page n'affirme pas le contraire.
- Raccourci : « pente » pour dérivée partielle, « en liste » pour vecteur ; assumés, cohérents avec l'épisode 06.

**Page 3 (mécanisme)**
- Hypothèse : J dérivable et ∇J ≠ 0 ; « la plus raide » au sens de la distance usuelle, a et b sur la même échelle.
- Domaine : « pour exemple » ; « Hors du centre » pose la condition, l'encadré traite le centre.
- Contre-exemple : au centre, ∇J = (0 ; 0), traité. Avec des échelles différentes pour a et b, la direction la plus raide changerait : non abordé, sans erreur (carte à la même échelle sur les deux axes).
- Raccourci : « Vu d'en haut, son creux devient une carte » : image de la carte de niveaux (OpenStax : « topographical map ») ; assumé.

**Page 4 (exemple chiffré)**
- Hypothèse : J = a² + 3b² précisément ; règles de la constante, de la puissance, du multiple et de la somme.
- Domaine : dit (« Pour J = a² + 3b² »).
- Contre-exemple : aucun ; les quatre lignes du tableau sont exactes.
- Raccourci : quand seul b bouge, la pente nulle de a² n'est pas redite ; le lecteur la déduit de la phrase précédente. Acceptable.

**Page 5 (fin)**
- Hypothèse : celles des pages 2 et 3.
- Domaine : « Sur la carte » limite le point 3 à l'exemple.
- Contre-exemple : le centre (∇J nul), traité page 3.
- Raccourci : le point 3 omet « Hors du centre » ; couvert par « Sur la carte » et l'encadré de la page 3.

**Texte du post**
- Hypothèse : deux réglages, coût J = a² + 3b² (un seul creux, en (0 ; 0)), a et b mesurés sur la même échelle pour l'angle.
- Domaine : l'exemple est posé (« Prenons ») ; les chiffres valent au point (1 ; 1) (« ici »).
- Contre-exemple : sur un coût aux lignes de niveau circulaires (MIT, w = (x² + y²)/3), l'opposé du gradient vise exactement le creux ; le post dit « pas forcément », ce qui reste juste.
- Raccourci : « comment l'atteint-on quand même ? En la recalculant à chaque petit pas » : en pratique on s'en approche, et à condition que le pas soit assez petit (sujet du Nº 08) ; assumé pour une annonce. L'accroche dépasse 150 caractères (avertissement) : la troisième ligne, qui porte la nuance, risque d'être sous « voir plus ».

Images réelles : aucune pour cet épisode (dossier `assets/images/candidats/07/` absent) ; rien à contrôler.
