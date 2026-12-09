# Relecture · Nº 06 · La pente d'une courbe : la dérivée

Relu le 2026-11-14, sur la version réécrite une deuxième fois pour la compréhension (section « Compréhension,
deuxième passage » de `sortie/06/corrections.md`) ; texte du post pris dans le bloc `linkedin` de
`contenu/06.yaml`. Les affirmations du carrousel sont justes ; les valeurs du tableau de la page 4 sont recalculées
et justes (le rapport vaut exactement 6 + h). Aucune règle éditoriale n'est enfreinte.

La nouvelle conclusion de la page 4 (« Ce rapport est la pente entre deux points proches ») est juste : le rapport
hausse de J ÷ h est la pente de la droite qui joint les points a = 3 et a = 3 + h de la courbe (OpenStax 3.1).
Mais aucun extrait de `sources/06/` ne la porte (D2L 2.4 ne parle pas de droite entre deux points) : voir D1.

Suite de la relecture précédente (même jour) :
- D1 (« un peu » en page 3) : toujours ouvert, devenu simple car la page est passée de 55 à 41 mots (D2 ci-dessous).
- D2 (étiquette « pente 0 ») : toujours ouvert, le décalage `[26, -22]` n'a pas changé (D3 ci-dessous).
- D3 (fonction `taux` dans `calculs/`) : toujours ouvert, la fonction n'existe pas (D4 ci-dessous).
- D4 (sources du post) : toujours ouvert, `sources/06/extraits.yaml` n'a pas changé (D5 ci-dessous).
- D5 (« un seul réglage » dans le post) : réglé par la réécriture (« quand on bouge un peu un réglage », « toutes
  les valeurs d'un réglage une par une ») ; le cas d'un réglage à la fois est dit.
- D6 (pente nulle dans le post) : « cette information suffit » a disparu, mais la nouvelle dernière phrase porte la
  même affirmation sans réserve (D6 ci-dessous).

**Avertissement scientifique (en tête, charte « La validation scientifique »)** : page 3, « Si la pente est
positive, $J$ monte quand $a$ augmente » n'est vrai que pour un petit déplacement de $a$, et la page 2 ne dit plus
« bouge un peu » (remplacé par « ici »). En $a$ = −2 (pente −4), passer à $a$ = 3 fait monter $J$ de 4 à 9. Voir D2.

## Mises en conformité (appliquées automatiquement)

Aucune. Pas de tiret long ; pas de citation entre guillemets ; pas de chiffre réel à dater (80 km/h est un exemple,
les autres nombres sont des valeurs de $J$($a$) = $a$²) ; pas de formule absolue ; pas d'image réelle, donc pas de
crédit.

## Décisions de l'utilisateur

### D1 · Page 4, `conclusion` : « la pente entre deux points proches » n'a pas d'extrait source

- **Constat** : « Ce rapport est la pente entre deux points proches » est juste (pente de la droite qui joint
  $a$ = 3 et $a$ = 3 + $h$ sur la courbe : 7 pour $h$ = 1, de (3 ; 9) à (4 ; 16)), mais aucun extrait de
  `sources/06/extraits.yaml` ne le dit : D2L 2.4 donne la limite du rapport, pas sa lecture comme pente entre deux
  points. Nuance mineure : pour $h$ = 1, les deux points ne sont pas vraiment « proches » ; la phrase suivante
  (« Quand $h$ rapetisse ») corrige l'impression, et OpenStax pose lui aussi $h$ « close to 0 ».
- **Source vérifiée** : OpenStax, *Calculus Volume 1*, 3.1 « Defining the Derivative »,
  https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative : « We can then calculate the slope
  of the line through the points (a,f(a)) and (a+h,f(a+h)). » ; « replacing x with a+h, where h is a value close to
  0 » ; « Furthermore, the secant lines themselves approach the tangent line to the function at a, which represents
  the limit of the secant lines. »
- **Correction proposée** (option A) : texte inchangé ; ajouter OpenStax 3.1 à la fiche (`references.cours`) et à
  `sources/06/extraits.yaml` :
  ```yaml
  - id: openstax-secante
    reference: https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative
    lu_sur: https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative
    lu_le: 2026-11-14
    extrait: We can then calculate the slope of the line through the points (a,f(a)) and (a+h,f(a+h)).
    appuie: "Exemple chiffré : la hausse de J divisée par h est la pente entre deux points de la courbe."
  - id: openstax-limite-secantes
    reference: https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative
    lu_sur: https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative
    lu_le: 2026-11-14
    extrait: Furthermore, the secant lines themselves approach the tangent line to the function at a, which represents the limit of the secant lines.
    appuie: "Exemple chiffré : quand h rapetisse, cette pente approche celle de la tangente."
  ```
  et ajouter `openstax-secante, openstax-limite-secantes` aux `sources` de la page 4.
- **Option recommandée** : A, la phrase est juste et aide le débutant (blocage relevé par le lecteur) ; il ne lui
  manque que sa source. Option B, si vous voulez une phrase vraie pour chaque ligne du tableau (55 mots tenus) :
  - `texte` avant : « Une règle donne la pente de $a$² : 2 × $a$, notée $J′$($a$). » ; après : « La pente de $a$²
    est 2 × $a$, notée $J′$($a$). » (suite inchangée)
  - `conclusion` avant : « Ce rapport est la pente entre deux points proches. » ; après : « Ce rapport est la pente
    entre deux points de la courbe. » (suite inchangée)
  Avec B, relancer `serie verifier 06` et la note de compréhension.
- **Décision** : oui / non / autre

### D2 · Page 3, `texte` : le sens du signe ne vaut que pour un petit déplacement

- **Constat** : « Si la pente est positive, $J$ monte quand $a$ augmente » ne dit pas que c'est vrai seulement pour
  un petit déplacement ; la page 2 disait « bouge un peu », elle dit maintenant « ici ». La page est à 41 mots :
  l'ajout tient sans rien retirer.
- **Source vérifiée** : Goodfellow, Bengio, Courville, *Deep Learning*, ch. 4, section 4.3,
  https://www.deeplearningbook.org/contents/numerical.html (lue via r.jina.ai) : « f(x − ε sign(f′(x))) is less than
  f(x) for small enough ε » (le ε est perdu par l'extraction, rétabli comme dans l'original).
- **Correction proposée** :
  - avant : « Si la pente est positive, $J$ monte quand $a$ augmente. »
  - après : « Si la pente est positive, $J$ monte quand $a$ augmente un peu. » (suite inchangée, 43 mots)
- **Option recommandée** : oui, deux mots et l'hypothèse est dite là où elle sert. Autre option : ne rien changer,
  « ici » en page 2 portant le caractère local. Relancer `serie verifier 06` et la note de compréhension.
- **Décision** : oui / non / autre

### D3 · Page 3, visuel : l'étiquette « pente 0 » touche la courbe

- **Constat** : sur la planche, « pente 0 » est posée sur la branche droite du U, juste à droite du creux
  (`points[1].decalage: [26, -22]`, inchangé par le déplacement du visuel), et se lit mal.
- **Source vérifiée** : rendu `sortie/06/planche.png` (vue 3). Question de mise en page, aucune source web utile.
- **Correction proposée** :
  - avant : `- {theta: 0, decalage: [26, -22]}`
  - après : `- {theta: 0, decalage: [26, -48]}`
- **Option recommandée** : oui, simple réglage de paramètre. Autre option : `[-110, -48]`, l'étiquette à gauche du
  creux. Contrôler le rendu après coup.
- **Décision** : oui / non / autre

### D4 · Page 4, visuel : « hausse de J » et « hausse ÷ h » ne viennent d'aucune fonction de `calculs/`

- **Constat** : `J(3 + h)` vient de `calculs.descente_gradient.erreur`, mais la hausse et le rapport sont calculés à
  la main (commentaire de `lignes`) ; `calculs/descente_gradient.py` n'a pas de fonction qui les donne. La règle
  « chaque chiffre vient d'une fonction de `calculs/` » n'est donc pas tenue, ce que `serie verifier` ne détecte pas.
  Valeurs recalculées, justes : 7 ; 6,5 ; 6,2 ; 6,1.
- **Source vérifiée** : D2L 2.4, https://d2l.ai/chapter_preliminaries/calculus.html : « Setting x=1, we see that
  \frac{f(x+h) - f(x)}{h} approaches 2 as h approaches 0. »
- **Correction proposée** : ajouter dans `calculs/descente_gradient.py` :
  ```python
  def taux(theta: float, h: float, a: float = 1.0) -> dict[str, float]:
      """Écart h, J(θ + h), hausse J(θ + h) − J(θ) et rapport hausse ÷ h (épisode 06)."""
      haut = erreur(theta + h, a)
      hausse = haut - erreur(theta, a)
      return {"h": h, "j": haut, "hausse": hausse, "rapport": hausse / h}
  ```
  et dans `contenu/06.yaml` :
  - avant : `lignes:  # calculs.descente_gradient.erreur(3 + h), erreur(3 + h) − erreur(3), puis ÷ h (arrondi à 2 décimales)`
  - après : `lignes:  # calculs.descente_gradient.taux(3, h) pour h = 1 ; 0,5 ; 0,2 ; 0,1 (arrondi à 2 décimales)`
  Les valeurs du tableau ne changent pas.
- **Option recommandée** : oui, chaque chiffre est alors rattaché à une fonction. Autre option : laisser en l'état
  et le noter dans AMBIGUITES.md.
- **Décision** : oui / non / autre

### D5 · Post : deux affirmations sans extrait dans `sources/06/extraits.yaml`

- **Constat** : « Le compteur de votre voiture affiche une dérivée » (paragraphes 1 et 2) et « un coût qui mesure
  ses erreurs : plus le coût est bas, moins le modèle se trompe » (paragraphe 3) ne sont rattachés à aucun extrait
  ni à une référence de la fiche. Les deux sont justes.
- **Source vérifiée** :
  - OpenStax, *Calculus Volume 1*, 3.4 « Derivatives as Rates of Change »,
    https://openstax.org/books/calculus-volume-1/pages/3-4-derivatives-as-rates-of-change : « The velocity of the
    object at time t is given by v(t)=s′(t). » et « It is also important to introduce the idea of speed, which is
    the magnitude of velocity. »
  - D2L 3.1, https://d2l.ai/chapter_linear-regression/linear-regression.html : « The loss will usually be a
    nonnegative number where smaller values are better and perfect predictions incur a loss of 0. »
- **Correction proposée** : texte du post inchangé ; ajouter à la fiche (`references.cours`) OpenStax 3.4 et D2L 3.1
  (avec OpenStax 3.1 de D1), et à `sources/06/extraits.yaml` :
  ```yaml
  - id: openstax-vitesse
    reference: https://openstax.org/books/calculus-volume-1/pages/3-4-derivatives-as-rates-of-change
    lu_sur: https://openstax.org/books/calculus-volume-1/pages/3-4-derivatives-as-rates-of-change
    lu_le: 2026-11-14
    extrait: The velocity of the object at time t is given by v(t)=s′(t).
    appuie: "Post : le compteur affiche une vitesse, la dérivée de la position par rapport au temps."
  - id: openstax-speed
    reference: https://openstax.org/books/calculus-volume-1/pages/3-4-derivatives-as-rates-of-change
    lu_sur: https://openstax.org/books/calculus-volume-1/pages/3-4-derivatives-as-rates-of-change
    lu_le: 2026-11-14
    extrait: It is also important to introduce the idea of speed, which is the magnitude of velocity.
    appuie: "Post : le compteur affiche la valeur de la vitesse, sans le sens."
  - id: d2l-perte
    reference: https://d2l.ai/chapter_linear-regression/linear-regression.html
    lu_sur: https://d2l.ai/chapter_linear-regression/linear-regression.html
    lu_le: 2026-11-14
    extrait: The loss will usually be a nonnegative number where smaller values are better and perfect predictions incur a loss of 0.
    appuie: "Post : plus le coût est bas, moins le modèle se trompe."
  ```
- **Option recommandée** : oui, OpenStax (manuel ouvert) est plus proche d'une source primaire que la presse ou
  Wikipédia. Autre option : Wikipédia « Dérivée », en français, à la place d'OpenStax 3.4.
- **Décision** : oui / non / autre

### D6 · Post, dernière phrase : la pente nulle n'indique aucun sens

- **Constat** : « elle indique dans quel sens bouger pour que le coût baisse » est faux quand la dérivée est nulle
  (au creux, au sommet d'une bosse) : elle ne dit alors rien du sens. Le carrousel le dit (encadré de la page 3),
  pas le post.
- **Source vérifiée** : DLB ch. 4, section 4.3, https://www.deeplearningbook.org/contents/numerical.html :
  « When f′(x) = 0, the derivative provides no information about which direction to move. »
- **Correction proposée** :
  - avant : « La dérivée ne donne pas le meilleur réglage d'un coup : elle indique dans quel sens bouger pour que le
    coût baisse. »
  - après : « La dérivée ne donne pas le meilleur réglage d'un coup : tant qu'elle n'est pas nulle, elle indique
    dans quel sens bouger pour que le coût baisse. »
- **Option recommandée** : oui, cinq mots et la nuance du carrousel est dans le post. Autre option : ne rien changer,
  le post restant un aperçu et le carrousel portant la nuance. Avec oui, relancer `serie verifier 06` et la note de
  compréhension du post (8,75 aujourd'hui).
- **Décision** : oui / non / autre

## Contrôles automatiques (serie verifier)

Recopie de `sortie/06/verification.md` :

Résultat : aucune erreur bloquante, 2 avertissement(s).

Avertissements :
- page 2 (ouverture) : 31 mots, proche de la limite de 32
- page 4 (exemple) : 55 mots, proche de la limite de 55

Mesures :

| Page | Mots | Vide au-dessus du pied (px) |
| --- | ---: | ---: |
| 1 | 6 | 59 |
| 2 | 31 | 130 |
| 3 | 41 | 97 |
| 4 | 55 | 195 |
| 5 | 0 | 6 |

Seuil de remplissage : 233 px.

## Affirmations et sources

Sources relues le 2026-11-14 : D2L 2.4, https://d2l.ai/chapter_preliminaries/calculus.html ; DLB ch. 4,
https://www.deeplearningbook.org/contents/numerical.html (via r.jina.ai) ; OpenStax Calculus Vol. 1, 3.1 et 3.4 ;
D2L 3.1.

| Page | Affirmation | Extrait | Vérifiée sur |
| --- | --- | --- | --- |
| 2 (rappel) | Nº 05 : le coût J dessine un U selon a, le meilleur réglage est au creux ; ici J = a², le U le plus simple | (renvoi au Nº 05) | `contenu/05.yaml` ; cas particulier dit (« le U le plus simple ») |
| 2 | La tangente est la droite qui touche la courbe en un point | d2l-tangente | D2L 2.4 : « its tangent line y = 2x - 3 at x=1, where the coefficient 2 is the slope of the tangent line » ; raccourci, voir Validation |
| 2 | Sa pente, la dérivée | d2l-pente, dlb-pente | D2L 2.4 : « Note that derivatives tell us the slope of a function at a particular location. » ; DLB 4.3 : « The derivative f′(x) gives the slope of f(x) at the point x. » |
| 2 | Elle dit si J monte ou descend ici, et à quelle vitesse | d2l-taux, d2l-instantane, d2l-vitesse | D2L 2.4 : « Derivatives can tell us how rapidly a loss function would increase or decrease … » ; « instantaneous rate of change » |
| 2 (visuel) | En a = 2, un pas de 1 fait monter la tangente de 4 | d2l-puissance | 2 × 2 = 4 (`calculs.descente_gradient.pente(2)`) |
| 3 | Pente positive : J monte quand a augmente | dlb-positif | DLB fig. 4.1 : « For x > 0, we have f′(x) > 0, so we can decrease f by moving leftward. » ; vrai pour un petit pas (D2) |
| 3 | Négative : J descend | dlb-negatif | DLB fig. 4.1 : « For x < 0, we have f′(x) < 0, so we can decrease f by moving rightward. » |
| 3 | Nulle : la courbe est plate, comme au creux | dlb-minimum, dlb-critique | DLB : « Global minimum at x = 0. » ; « A critical point is a point with zero slope. » |
| 3 | Plus la pente est forte, plus J change vite | d2l-vitesse | D2L 2.4 : « how rapidly a loss function would increase or decrease » ; « forte » au sens de raide, montée ou descente (visuel : −4 et 6) |
| 3 (visuel) | Pentes −4 en a = −2, 0 en a = 0, 6 en a = 3 | d2l-puissance | 2 × a, recalculé |
| 3 (encadré) | Une pente nulle ne prouve pas qu'on est au creux : au sommet d'une bosse, elle est nulle aussi | dlb-types | DLB fig. 4.2 : « … a local maximum, which is higher than the neighboring points … » |
| 3 (encadré) | Là, elle n'indique pas de quel côté bouger a pour faire baisser J | dlb-sans-direction | DLB 4.3 : « When f′(x) = 0, the derivative provides no information about which direction to move. » |
| 4 | Une règle donne la pente de a² : 2 × a, notée J′(a) | d2l-puissance, d2l-instantane | D2L 2.4, règle de la puissance (n = 2) |
| 4 | En a = 3, elle vaut 6 | d2l-puissance | 2 × 3 = 6 |
| 4 (tableau) | J(4) = 16 ; J(3,5) = 12,25 ; J(3,2) = 10,24 ; J(3,1) = 9,61 ; hausses 7 ; 3,25 ; 1,24 ; 0,61 ; rapports 7 ; 6,5 ; 6,2 ; 6,1 | d2l-numerique, d2l-limite | Recalculé : rapport = 6 + h, exact ; traçabilité : D4 |
| 4 (conclusion) | Ce rapport est la pente entre deux points proches | aucun (D1) | OpenStax 3.1 : « We can then calculate the slope of the line through the points (a,f(a)) and (a+h,f(a+h)). » |
| 4 (conclusion) | Quand h rapetisse, il approche 6, la pente de la tangente | d2l-limite, d2l-numerique | D2L 2.4 : « This limit tells us what the ratio … converges to as we shrink its size to zero. » ; OpenStax 3.1 : « the secant lines themselves approach the tangent line » |
| 5 | Trois points de rappel, question renvoyant à la page 3, Nº 07 « Le gradient », « Mais un modèle a souvent des milliers de réglages. » | (rien de nouveau) | Fiche 06 (`episode_suivant`) ; le point 1 dit « à quelle vitesse », comme la page 2 |
| Post | Le compteur de votre voiture affiche une dérivée ; il dit à quel rythme votre position change, à cet instant | aucun (D5) | OpenStax 3.4 : « The velocity of the object at time t is given by v(t)=s′(t). » ; « speed, which is the magnitude of velocity » |
| Post | Un coût mesure les erreurs ; plus il est bas, moins le modèle se trompe | aucun (D5) | D2L 3.1 : « smaller values are better and perfect predictions incur a loss of 0 » |
| Post | La dérivée du coût indique si le coût monte ou descend quand on bouge un peu un réglage, et à quelle vitesse, là où l'on se trouve | d2l-vitesse, dlb-petit-pas | D2L 2.4 : « increase or decrease each parameter by an infinitesimally small amount » (un réglage à la fois : dit) |
| Post | On n'a pas besoin d'essayer toutes les valeurs d'un réglage une par une | d2l-optimisation | D2L 2.4 : « we repeatedly update our parameters in order to decrease the loss function » |
| Post | Elle ne donne pas le meilleur réglage d'un coup : elle indique dans quel sens bouger pour que le coût baisse | d2l-optimisation, dlb-sans-direction | DLB 4.3 ; sauf pente nulle (D6) |

Images : aucune image réelle (`assets/images/candidats/06/` n'existe pas). La couverture est le motif Courbe
`tangentes` de la bibliothèque (courbe en U, tangentes qui descendent, plate au creux et qui monte, le robot pointe
celle qui monte), conforme à la fiche (« courbe avec des tangentes en plusieurs points », geste « pointer »).

À l'œil (planche) : lecture fluide ; la page 3 respire mieux qu'avant (97 px de vide au lieu de 19). Une remarque :
l'étiquette « pente 0 » de la page 3 (D3). La page 4 garde un vide sous la conclusion (195 px, sous le seuil de
233 px, accepté par le code).

## Validation scientifique

**Page 2 (ouverture)**
- Hypothèse : J dérivable au point ; un seul réglage a ; J = a², le U le plus simple du Nº 05.
- Domaine : dit (« Prenons le U le plus simple », « ici »).
- Contre-exemple : sur le U, la droite verticale a = 2 touche aussi la courbe en un seul point sans être la
  tangente ; une courbe à angle (J = |a| en 0) n'a pas de tangente unique. Hors du cas traité, que le visuel lève.
- Raccourci : « touche » pour « touche en suivant sa direction » (le « sans la traverser » proposé par le lecteur,
  faux à un point d'inflexion, n'a pas été retenu, à juste titre) ; « à quelle vitesse » pour « taux de variation
  instantané ». Assumés, la page étant à 31 mots sur 32.

**Page 3 (mécanisme)**
- Hypothèse : le sens donné par le signe ne vaut que pour un petit déplacement de a.
- Domaine : non dit sur cette page (D2).
- Contre-exemple : en a = −2 (pente −4), aller jusqu'à a = 3 fait monter J de 4 à 9. Pour l'encadré : une pente
  nulle peut aussi signaler un point ni creux ni bosse (palier de a³ en 0, point selle de DLB fig. 4.2) ; l'encadré
  dit « aussi », sans prétendre tout lister : il n'est pas faux.
- Raccourci : « plus la pente est forte » pour « plus sa valeur, signe mis à part, est grande » ; juste si « forte »
  se lit « raide », ce que le visuel (−4 et 6) soutient. Assumé.

**Page 4 (exemple chiffré)**
- Hypothèse : J(a) = a² exactement ; pente par la règle de la puissance (n = 2) ; h > 0.
- Domaine : dit (« la pente de a² », « En a = 3 »).
- Contre-exemple : pour h = 1, les deux points (3 ; 9) et (4 ; 16) ne sont pas « proches » au sens courant (D1,
  option B) ; pour une autre courbe, l'écart au 6 n'est pas exactement h, mais la page ne généralise pas.
- Raccourci : « une règle donne » sans démontrer la règle ; « la pente entre deux points » pour « la pente de la
  droite qui joint deux points de la courbe » ; « il approche 6 » pour la limite. Assumés et justes.

**Page 5 (fin)**
- Hypothèse : celles des pages 2 à 4 ; rien de nouveau.
- Domaine : résumé ; « Pente positive : J monte » sans « un peu », acceptable pour un résumé.
- Contre-exemple : celui de la page 3.
- Raccourci : assumé, c'est le rôle de la page.

**Post LinkedIn**
- Hypothèse : un réglage bougé à la fois (dit : « quand on bouge un peu un réglage ») ; dérivée non nulle au point
  (non dit, D6).
- Domaine : « bouge un peu », « là où l'on se trouve » : le caractère local est dit.
- Contre-exemple : au creux ou au sommet d'une bosse, la dérivée est nulle et ne donne aucun sens (D6).
- Raccourci : le compteur affiche la vitesse sans son sens (OpenStax : « speed, which is the magnitude of
  velocity »), alors que la dérivée du coût a un signe ; le post ne prête au compteur que le rythme et ajoute le sens
  pour la dérivée seule : l'analogie tient.
