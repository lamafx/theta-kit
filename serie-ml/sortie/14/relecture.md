# Relecture · Nº 14 · La régression polynomiale

Relu le 2026-11-14. Sources lues sur le web : MLCC « Polynomial transforms », scikit-learn « Preprocessing data »
(8.3.7), scikit-learn « Linear Models » (1.1.16), D2L 3.6 « Generalization », scikit-learn « Underfitting vs.
Overfitting ». Pas d'image réelle dans cet épisode (pas de dossier `assets/images/candidats/14/`) ; la couverture est
le motif `nuage` de la bibliothèque.

**Avertissement scientifique en tête** : la page 4 annonce « 18 nouveaux points » alors que le graphique n'en
montre que 17, et ces points cerclés sont dessinés décalés d'un demi-pas par rapport à l'abscisse où leur valeur a été
tirée (D1 et D2). Le message de la page reste juste, mais le texte et le dessin ne correspondent pas exactement.

## Mises en conformité (appliquées automatiquement)

Aucune. Pas de tiret long, pas de citation entre guillemets, pas de chiffre daté à sourcer (les 18 points sont dits
« d'illustration »), pas de crédit d'image, pas de formule absolue non justifiée.

## Décisions de l'utilisateur

### D1 · Page 4, `texte` : « 18 nouveaux points », mais 17 sont dessinés

- **Constat** : la page 4 (`texte`) dit « Voici 18 nouveaux points, cerclés », or la planche montre 17 cercles :
  la famille `nuage/ajustement` ne dessine que `autres[:-1]`, soit `nouveaux.n` moins un point.
- **Source vérifiée** : le code de rendu, `bibliotheque/nuage.py`, lignes 356 à 359 :
  « for x, y in autres[:-1]) ». Compté sur `sortie/14/page-04.png` : 17 cercles.
- **Correction proposée** :
  - avant : « Voici 18 nouveaux points, cerclés, tirés de la même relation (en tirets gris). »
  - après : « Voici de nouveaux points, cerclés, tirés de la même relation (en tirets gris). »
- **Option recommandée** : la correction ci-dessus, parce qu'elle ne dépend pas d'un détail du code et ne change
  pas le graphique. Autre option : garder « 18 » et passer `nouveaux: {n: 19, graine: 41}` dans `visuel.params`,
  ce qui retire d'autres points au hasard ; il faudrait alors revoir la page rendue.
- **Décision** : oui / non / autre

### D2 · Page 4, graphique : les nouveaux points sont dessinés à côté de leur abscisse

- **Constat** : dans `nuage/ajustement`, chaque nouveau point est tiré en `x` (valeur `y` de la relation en `x`,
  plus le bruit) puis dessiné en `x` plus un demi-pas ; il n'est donc pas exactement « tiré de la même relation »
  à l'endroit où on le voit. Estimation (pente de la relation × demi-pas, demi-pas ≈ 0,16) : écart d'environ 0,2
  vers x = 2,2 et d'environ 0,4 près du bord droit, pour un bruit d'écart-type 0,55.
- **Source vérifiée** : `bibliotheque/nuage.py`, ligne 358 : « cercle(*r.pt(x + (p["abscisses"][1] -
  p["abscisses"][0]) / (2 * (nv["n"] - 1)), y), rayon + 1) » ; `calculs/nuage.py`, `autour_d_un_polynome` :
  « y = sum(c * x ** i for i, c in enumerate(coefficients)) ».
- **Correction proposée** : la bibliothèque est verrouillée hors session de design ; ajouter à `AMBIGUITES.md` :
  « `nuage/ajustement`, option `nouveaux` : tirer les nouveaux points directement aux abscisses décalées (calculer
  `y` en `x + demi-pas`) au lieu de décaler des points tirés en `x`, et dessiner les `n` points annoncés. »
- **Option recommandée** : l'inscrire dans `AMBIGUITES.md` et publier tel quel ; l'écart reste sous le bruit et
  le message de la page (le degré 15 rate plusieurs points nouveaux, surtout aux bords) ne dépend pas de lui.
  Autre option : attendre la session de design avant de passer l'épisode à « relu ».
- **Décision** : oui / non / autre

### D3 · Page 2, `texte` : « L'ajustement ne change pas » suppose des caractéristiques à la même échelle

- **Constat** : page 2 (`texte`) et schéma « Mesurer le coût, Lire le gradient, Faire un pas » : la méthode est
  bien la même, mais x³ grandit vite (x va jusqu'à 5,8 ici, x³ jusqu'à 195) ; MLCC conseille de normaliser une
  caractéristique dont l'échelle change. Le calcul de l'épisode le fait d'ailleurs (`calculs/polynome.py` ramène x
  entre -1 et 1). L'hypothèse n'est qu'évoquée par le rappel du Nº 13.
- **Source vérifiée** : Google, MLCC « Numerical data: Polynomial transforms »,
  https://developers.google.com/machine-learning/crash-course/numerical-data/polynomial-transforms :
  « If you transform a feature in a way that changes its scale, you should consider experimenting with normalizing
  it as well. »
- **Correction proposée** (27 mots aujourd'hui, 55 au plus) :
  - avant : « … chacune avec son poids. L'ajustement ne change pas. »
  - après : « … chacune avec son poids. L'ajustement ne change pas. Comme $x$³ grandit vite, on remet souvent
    les caractéristiques à la même échelle (Nº 13). »
- **Option recommandée** : oui, parce que la condition est dite là où l'affirmation est faite et le terme
  « même échelle » est celui du Nº 13. Autre option : ne rien changer, le rappel du Nº 13 en haut de page servant
  d'indice.
- **Décision** : oui / non / autre

### D4 · Page 3, cas « Degré 3 », `texte` : « la courbe la retrouve » est un peu fort

- **Constat** : le polynôme de degré 3 des moindres carrés s'approche de la relation d'origine sans être exactement
  elle (les points sont bruités) ; « la retrouve » peut se lire comme « la retrouve exactement ».
- **Source vérifiée** : scikit-learn, « Underfitting vs. Overfitting »,
  https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html :
  « A polynomial of degree 4 approximates the true function almost perfectly. »
- **Correction proposée** :
  - avant : « Les points viennent d'une relation de degré 3 : la courbe la retrouve. »
  - après : « Les points viennent d'une relation de degré 3 : la courbe s'en approche de près. »
- **Option recommandée** : oui, même longueur et plus exact. Autre option : garder « la retrouve », raccourci
  acceptable pour un débutant.
- **Décision** : oui / non / autre

### D5 · Texte du post : « il se trompe lourdement » n'est ni chiffré ni montré tel quel

- **Constat** : le post dit « face à de nouveaux points tirés de la même relation, il se trompe lourdement » ;
  le carrousel ne donne pas l'erreur sur les nouveaux points (seule « MSE sur les premiers points : 0,01 » est
  affichée) et dit plus prudemment « passe loin de plusieurs d'entre eux ».
- **Source vérifiée** : scikit-learn, « Underfitting vs. Overfitting »,
  https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html :
  « for higher degrees the model will overfit the training data, i.e. it learns the noise of the training data. »
  (la source dit qu'il apprend le bruit, pas l'ampleur de l'erreur sur nos points).
- **Correction proposée** :
  - avant : « face à de nouveaux points tirés de la même relation, il se trompe lourdement. »
  - après : « face à de nouveaux points tirés de la même relation, il passe loin de plusieurs d'entre eux. »
- **Option recommandée** : oui, le post dit alors exactement ce que montre la page 4. Autre option : calculer par
  `calculs/` la MSE sur les nouveaux points et l'afficher en page 4 (`textes.erreur`) puis la citer dans le post.
- **Décision** : oui / non / autre

### D6 · Pages 3 et 4, à l'œil : la courbe de degré 15 traverse l'étiquette d'erreur

- **Constat** : en page 4, la pointe droite de la courbe orange monte à travers « MSE sur les premiers points :
  0,01 » (entre « premiers » et « points ») ; en page 3, panneau « Degré 15 », elle touche « degré 15 » et
  « 0,01 ». Le halo blanc garde le texte lisible, mais l'œil bute dessus.
- **Source vérifiée** : `sortie/14/page-04.png` et `sortie/14/page-03.png` ; position de l'étiquette fixée par
  `bibliotheque/nuage.py`, ligne 364 (« x=float(larg - 24), y=float(34 + 30 * i) »).
- **Correction proposée** : `contenu/14.yaml` ne permet pas de déplacer l'étiquette ; ajouter à `AMBIGUITES.md` :
  « `nuage/ajustement` : l'étiquette de courbe et d'erreur, en haut à droite, est traversée par un polynôme de haut
  degré qui sort du cadre au bord droit ; la placer hors de la zone tracée ou couper la courbe sous l'étiquette. »
- **Option recommandée** : l'inscrire dans `AMBIGUITES.md` et publier tel quel (le texte reste lisible). Autre
  option : la corriger en session de design avant publication.
- **Décision** : oui / non / autre

### D7 · `sources/14/extraits.yaml` : deux extraits MLCC introuvables mot pour mot

- **Constat** : `mlcc-non-lineaire` (« Synthetic features, like polynomial transforms, enable linear models… ») et
  `mlcc-puissance` (« Polynomial transforms involve raising an existing feature to a power… ») ne figurent pas dans
  le texte de la page MLCC lue le 2026-11-14 (ils viennent peut-être d'un résumé de page que la lecture ne montre
  pas). Le texte publié n'en dépend pas : `mlcc-carre`, `mlcc-meme-entrainement` et `mlcc-exposant` appuient les
  mêmes affirmations.
- **Source vérifiée** : MLCC « Numerical data: Polynomial transforms »,
  https://developers.google.com/machine-learning/crash-course/numerical-data/polynomial-transforms : la phrase la
  plus proche est « Usually the numerical feature of interest is multiplied by itself, that is, raised to some
  power. »
- **Correction proposée** : dans `sources/14/extraits.yaml`, retirer `mlcc-non-lineaire` ; pour `mlcc-puissance`,
  remplacer l'extrait par « Usually the numerical feature of interest is multiplied by itself, that is, raised to
  some power. » ; dans `contenu/14.yaml`, page 2, retirer `mlcc-non-lineaire` de `sources`.
- **Option recommandée** : oui, chaque extrait gardé doit se retrouver mot pour mot. Autre option : relire la page
  dans un navigateur et garder les deux extraits s'ils figurent dans son encadré de résumé, en le notant dans
  `lu_sur`.
- **Décision** : oui / non / autre

## Contrôles automatiques (serie verifier)

Recopie de `sortie/14/verification.md` :

- Résultat : aucune erreur bloquante, 0 avertissement(s).
- Mesures :

| Page | Mots | Vide au-dessus du pied (px) |
| --- | ---: | ---: |
| 1 | 3 | 54 |
| 2 | 27 | 110 |
| 3 | 37 | 28 |
| 4 | 42 | 141 |
| 5 | 0 | 6 |

- Seuil de remplissage : 233 px.

## Affirmations et sources

| Page | Affirmation | Extrait | Vérifiée sur |
| --- | --- | --- | --- |
| 2 | On ajoute x² et x³ aux caractéristiques, chacune avec son poids | mlcc-carre, mlcc-comme-les-autres, skl-transformees, d2l-regression-lineaire | MLCC Polynomial transforms ; SKL Preprocessing 8.3.7 ; D2L 3.6 (lus le 2026-11-14) |
| 2 | L'ajustement ne change pas | mlcc-meme-entrainement, skl-lineaire-en-w | MLCC (« Without changing how the linear model trains ») ; SKL Linear Models 1.1.16 (« can be solved by the same techniques ») ; voir D3 |
| 2 | Méthode simple et courante, rend le modèle plus souple | skl-complexite, skl-termes | SKL Preprocessing 8.3.7 |
| 2 | (sources listées) relation non linéaire, puissance | mlcc-non-lineaire, mlcc-puissance | introuvables mot pour mot, voir D7 |
| 3 | w₁·x + w₂·x² + … + b est un polynôme ; son degré est la plus haute puissance de x | d2l-degre, d2l-regression-lineaire | D2L 3.6 |
| 3 | Degré 1 : une droite passe à côté de la forme | ex-degre-1 | SKL Underfitting vs. Overfitting |
| 3 | Degré 3 : la courbe suit (retrouve) la relation de degré 3 | ex-degre-4 ; paramètres `polynome` de degré 3 dans `contenu/14.yaml` | SKL Underfitting vs. Overfitting ; voir D4 |
| 3 | Degré 15 : ondule en frôlant presque chaque point | skl-oscillations, ex-bruit | SKL Preprocessing 8.3.7 (Runge) ; SKL Underfitting vs. Overfitting |
| 3 | Plus le degré monte, plus la MSE sur ces points baisse (0,55 ; 0,14 ; 0,01) | d2l-erreur-baisse ; valeurs par `calculs/polynome.py` | D2L 3.6 (« lower (at worst, equal) training error ») |
| 3 | Comparer les degrés 1, 3 et 15 | ex-degres, ex-liste-degres | SKL Underfitting vs. Overfitting (« degrees = [1, 4, 15] ») |
| 4 | 18 nouveaux points tirés de la même relation | ex-nouveaux | voir D1 et D2 |
| 4 | Le degré 15 a appris la forme et le hasard des premiers points | ex-bruit, d2l-coller | SKL Underfitting vs. Overfitting (« it learns the noise ») ; D2L 3.6 |
| 4 | Un modèle se juge sur des points qu'il n'a jamais vus | ex-nouveaux | SKL Underfitting vs. Overfitting (« MSE on the validation set ») |
| 4 | Le chapitre 6 nommera ce piège et donnera des moyens de l'éviter | d2l-coller ; banque (Nº 25 à 29, chapitre « Bien généraliser ») | fiches 25 à 29 |
| Post | Le modèle reste linéaire, linéaire en ses poids, mêmes méthodes | skl-encore-lineaire, skl-lineaire-en-w | SKL Linear Models 1.1.16 (« this is still a linear model » ; « the model is linear in w ») |
| Post | 18 points, degré 15, erreur presque nulle | calculs (MSE 0,01) | page 3 |
| Post | Se trompe lourdement sur de nouveaux points | ex-bruit | non chiffré, voir D5 |
| 5 | Épisode suivant : Nº 15, La frontière de décision, « Prédire un nombre, on sait faire. Et prédire une catégorie ? » | fiche 14, `episode_suivant` ; fiche 15 | conforme |

## Validation scientifique

**Page 2 (ouverture)**
- Hypothèse : le modèle reste une somme pondérée (linéaire en ses poids) ; la même descente de gradient s'applique
  si les caractéristiques ont des échelles comparables.
- Domaine : une seule entrée x ; la condition d'échelle n'est pas écrite (voir D3).
- Contre-exemple : avec x jusqu'à 5,8 et x¹⁵ non normalisé, la descente de gradient à pas fixe devient
  pratiquement impossible à régler.
- Raccourci : « avec une entrée x » est dit ; le cas à plusieurs entrées (termes croisés) n'est pas abordé, ce
  qui est acceptable.

**Page 3 (comparaison)**
- Hypothèse : erreur mesurée sur les points d'ajustement ; polynômes de degré croissant emboîtés.
- Domaine : « sur ces points » et « 18 points d'illustration » sont dits.
- Contre-exemple : en général l'erreur peut rester égale en montant le degré (D2L : « at worst, equal ») ; la
  phrase vaut ici pour les trois degrés montrés, où elle baisse strictement.
- Raccourci : « la courbe la retrouve » (voir D4) ; le degré 1 pour une droite suppose un poids non nul, évident.

**Page 4 (piège)**
- Hypothèse : nouveaux points de la même relation et du même bruit, dans le même intervalle de x.
- Domaine : dit (« tirés de la même relation ») ; nombre et position des points à corriger (D1, D2).
- Contre-exemple : avec beaucoup plus de points d'ajustement, un degré élevé colle moins au hasard (D2L : moins
  d'exemples, plus de risque) ; non dit, mais la page parle de ces 18 points.
- Raccourci : le mot « sur-apprentissage » est renvoyé au chapitre 6, signalé.

**Page 5 (fin)**
- Rien de nouveau : les trois points reprennent les pages 2, 3 et 4 ; la question renvoie à la page 4.

**Texte du post**
- Hypothèse : « linéaire » au sens de linéaire en ses poids, dit explicitement.
- Domaine : une entrée x, 18 points ; dit.
- Contre-exemple : aucun non traité, hormis l'échelle des caractéristiques (D3) et l'ampleur de l'erreur (D5).
- Raccourci : la définition de la régression linéaire omet le biais b (« en additionnant le tout ») ; raccourci
  assumé, le biais apparaît en page 2 (schéma) et en page 3.

Relecture écrite : sortie/14/relecture.md (0 mises en conformité, 7 décisions).
