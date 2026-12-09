# Corrections de l'épisode 06

## Production (contrôles automatiques et rendu)

- Page 4 (exemple) : « 57 mots (titre et texte), 55 au plus ». Avant : « Plus $h$ rapetisse, plus le rapport s'approche de 6 : la pente de la tangente en $a$ = 3. » Après : « Quand $h$ rapetisse, le rapport s'approche de 6 : la pente en $a$ = 3. » (53 mots).
- Page 4 (vérification complète) : « page trop vide : 351 px entre le dernier bloc et le pied (seuil 233 px) ». Avant : trois écarts h (1 ; 0,5 ; 0,1), cadre de 330 px. Après : quatre écarts h (1 ; 0,5 ; 0,2 ; 0,1 ; rapport 6,2 pour h = 0,2, recalculé par calculs.descente_gradient.erreur), cadre de 450 px. Aucune nuance retirée.
- Couverture (rendu) : pivot de l'éventail du centre du fond [540, 390] à [660, 400], pour que le doigt du robot (geste « pointer ») montre le point au lieu de le cacher.

## Mises en conformité de la relecture (sortie/06/relecture.md)

Aucune : le relecteur n'en a relevé aucune (six décisions D1 à D6 attendent l'utilisateur).

## Réécriture du texte du post (2026-11-05, A63)

Demande de l'utilisateur : réécrire le post selon `theta-post/`, textes validés le 2026-11-05. Pages du carrousel inchangées.

- Avant : bloc `linkedin` en quatre parties (commit d57f104).
- Après : bloc `linkedin` en `texte` libre ; rapport dans `theta-post/episodes/brouillons/06_la-pente-d-une-courbe-la-derivee_v1.md`.

## Fin du post (2026-11-06)

Demande de l'utilisateur : varier les fins de post. Fin : petit défi remplacé par une synthèse en une phrase.

## Validation du 2026-11-06

Épisode relu et validé par l'utilisateur, qui a demandé le passage à « relu » et l'enregistrement de la relecture. Le sous-agent `relecteur` n'a pas été repassé sur le texte du post réécrit ; `sortie/06/relecture.md` reste le rapport précédent et ses décisions D n'ont pas été arbitrées une à une.

## Compréhension (2026-11-14, lecteur débutant : carrousel 7,5, post 8,1)

Décision de l'utilisateur : réécrire l'épisode pour qu'il passe 8,5. Aucune nuance retirée, aucun fait nouveau.

- Page 2, rappel (compréhension). Avant : « Nº 05 : le coût $J$ selon un réglage $a$ dessine un U ; ici, le plus simple, $J$ = $a$². » Après : « Nº 05 : le coût $J$ dessine un U selon le réglage $a$, et le meilleur réglage est au creux. Prenons le U le plus simple : $J$ = $a$². »
- Page 2, texte (compréhension ; reprend aussi le mot « frôle » proposé en D2). Avant : « La tangente suit la courbe en un point. Sa pente est la dérivée : le rythme auquel $J$ change quand le réglage $a$ bouge un peu. » Après : « La tangente est la droite qui frôle la courbe en un point. Sa pente, la dérivée, dit à quel rythme $J$ change quand $a$ bouge un peu. »
- Page 2, visuel (compréhension). Le côté vertical du triangle ne peut pas recevoir son propre « 4 » sans toucher `bibliotheque/` ; l'étiquette « pente 4 » est déplacée contre ce côté (`decalage` [-150, -14] → [124, -40]), pour qu'on lise que la montée de ce côté vaut la pente.
- Page 3, texte (compréhension). Avant : « Pente positive : $J$ monte quand $a$ augmente. Négative : $J$ descend. Nulle : c'est plat, comme au fond du creux. La taille de la pente dit la vitesse : en $a$ = 3, $J$ monte plus vite qu'il ne descend en $a$ = −2. » Après : « Si la pente est positive, $J$ monte quand $a$ augmente. Si elle est négative, $J$ descend. Si elle est nulle, la courbe est plate, comme au creux. Plus la pente est grande, signe mis à part, plus $J$ change vite : pente 6 en $a$ = 3, contre −4 en $a$ = −2. »
- Page 3, encadré (compréhension ; extraits dlb-positif, dlb-negatif, dlb-types). Avant : « Au sommet d'une bosse aussi, la pente est nulle : elle n'indique plus **de quel côté aller**. » Après : « Une pente non nulle dit de quel côté bouger $a$ pour faire baisser $J$. Mais au sommet d'une bosse, comme en haut d'une colline, la pente est nulle aussi : elle n'indique plus **de quel côté aller**. »
- Page 4, texte (compréhension ; extrait d2l-puissance). Avant : « Pour $J$($a$) = $a$², la dérivée est $J′$($a$) = 2$a$ : en $a$ = 3, la pente vaut 6. Vérifions : on bouge $a$ d'un petit écart $h$ et on divise la hausse de $J$ par $h$. » Après : « Une règle donne la dérivée de $a$² : 2 × $a$, notée $J′$($a$), « J prime de a ». En $a$ = 3, elle vaut 6. Vérifions : bougeons $a$ d'un petit écart $h$, divisons la hausse de $J$ par $h$. »
- Page 4, conclusion (limite de 55 mots). Avant : « Quand $h$ rapetisse, le rapport s'approche de 6 : la pente en $a$ = 3. » Après : « Quand $h$ rapetisse, le rapport s'approche de 6 : c'est la pente. »
- Page 5, épisode suivant (compréhension ; `banque/episodes/06-…yaml`, `transition`). Avant : « Mais un modèle a souvent des milliers de boutons. » Après : « Mais un modèle a souvent des milliers de réglages. »
- Page 5, point 1 (compréhension). Avant : « La dérivée est la pente de la tangente : le rythme auquel $J$ change. » Après : « La dérivée est la pente de la tangente, la droite qui frôle la courbe en un point : elle dit à quel rythme $J$ change. »
- Post, paragraphe 3 (compréhension). Avant : « Pour un modèle, la dérivée du coût joue ce rôle. » Après : « Un modèle de Machine Learning a des réglages, et un coût qui mesure ses erreurs : plus le coût est bas, moins le modèle se trompe. La dérivée du coût joue le rôle du compteur. » (suite inchangée)
- Post, paragraphe 4 (compréhension). Avant : « Cette information locale dispense d'essayer tous les réglages un par un. » Après : « Cette information suffit pour savoir dans quel sens bouger le réglage afin de faire baisser le coût, sans essayer tous les réglages un par un. »
- Post, paragraphe 5 (compréhension). Avant : « Une dérivée ne dit pas où aller : elle dit de quel côté commencer. » Après : « Une dérivée ne dit pas où se trouve le coût le plus bas : elle dit de quel côté commencer à chercher. »

## Compréhension, deuxième passage (2026-11-14, lecteur débutant : carrousel 7,92, post 8,75)

- Page 2, texte (compréhension ; la proposition « sans la traverser » n'est pas retenue, fausse en général). Avant : « La tangente est la droite qui frôle la courbe en un point. Sa pente, la dérivée, dit à quel rythme $J$ change quand $a$ bouge un peu. » Après : « La tangente est la droite qui touche la courbe en un point. Sa pente, la dérivée, dit si $J$ monte ou descend ici, et à quelle vitesse. »
- Page 3, texte (compréhension). Avant : « … Plus la pente est grande, signe mis à part, plus $J$ change vite : pente 6 en $a$ = 3, contre −4 en $a$ = −2. » Après : « … Plus la pente est forte, plus $J$ change vite. » (les pentes 6 et −4 restent sur le dessin)
- Page 3, encadré (compréhension). Avant : « Une pente non nulle dit de quel côté bouger $a$ pour faire baisser $J$. Mais au sommet d'une bosse, comme en haut d'une colline, la pente est nulle aussi : elle n'indique plus **de quel côté aller**. » Après : « Une pente nulle ne prouve pas qu'on est au creux : au sommet d'une bosse, elle est nulle aussi. Là, elle n'indique pas **de quel côté bouger** $a$ pour faire baisser $J$. »
- Page 3, visuel (vérification complète : pied de page poussé hors de la page). Cadre [920, 450] → [920, 420], origine [460, 400] → [460, 370], axe 410 → 380. Aucune nuance retirée.
- Page 4, titre (limite de 55 mots). Avant : « La pente en $a$ = 3, par le calcul. » Après : « La pente en $a$ = 3. »
- Page 4, texte (compréhension). Avant : « Une règle donne la dérivée de $a$² : 2 × $a$, notée $J′$($a$), « J prime de a ». En $a$ = 3, elle vaut 6. Vérifions : bougeons $a$ d'un petit écart $h$, divisons la hausse de $J$ par $h$. » Après : « Une règle donne la pente de $a$² : 2 × $a$, notée $J′$($a$). En $a$ = 3, elle vaut 6. Vérifions : bougeons $a$ d'un écart $h$, divisons la hausse de $J$ par $h$. »
- Page 4, conclusion (compréhension). Avant : « Quand $h$ rapetisse, le rapport s'approche de 6 : c'est la pente. » Après : « Ce rapport est la pente entre deux points proches. Quand $h$ rapetisse, il approche 6, la pente de la tangente. »
- Page 5, point 1 (cohérence avec la page 2). Avant : « … la droite qui frôle la courbe en un point : elle dit à quel rythme $J$ change. » Après : « … la droite qui touche la courbe en un point : elle dit à quelle vitesse $J$ change. »
- Post, paragraphe 3 (compréhension). Avant : « … Elle n'indique pas où se trouve le meilleur réglage. Elle indique dans quel sens le coût évolue si le réglage bouge un peu, et à quel rythme, là où l'on se trouve. » Après : « … Elle indique si le coût monte ou descend quand on bouge un peu un réglage, et à quelle vitesse, là où l'on se trouve. »
- Post, paragraphe 4 (compréhension, reprend D5 du relecteur). Avant : « Cette information suffit pour savoir dans quel sens bouger le réglage afin de faire baisser le coût, sans essayer tous les réglages un par un. » Après : « On n'a donc pas besoin d'essayer toutes les valeurs d'un réglage une par une. »
- Post, paragraphe 5 (compréhension). Avant : « Une dérivée ne dit pas où se trouve le coût le plus bas : elle dit de quel côté commencer à chercher. » Après : « La dérivée ne donne pas le meilleur réglage d'un coup : elle indique dans quel sens bouger pour que le coût baisse. »

## Compréhension, troisième passage (2026-11-14, lecteur débutant : carrousel 8,17, post 8,75)

- Page 2, rappel (compréhension). Avant : « … Prenons le U le plus simple : $J$ = $a$². » Après : « … Prenons le U le plus simple : $J$ = $a$², c'est-à-dire $a$ multiplié par $a$. »
- Page 3, encadré (compréhension ; extraits dlb-types et dlb-sans-direction, nuance gardée). Avant : « Une pente nulle ne prouve pas qu'on est au creux : au sommet d'une bosse, elle est nulle aussi. Là, elle n'indique pas **de quel côté bouger** $a$ pour faire baisser $J$. » Après : « Une courbe peut aussi être plate au sommet d'une bosse, là où $J$ est plus haut qu'autour. Une pente nulle ne dit donc pas si l'on est au creux ou au sommet, ni **de quel côté bouger** $a$. »
- Page 4, texte (compréhension ; la notation $J′$ est retirée, une notion de moins). Avant : « Une règle donne la pente de $a$² : 2 × $a$, notée $J′$($a$). En $a$ = 3, elle vaut 6. Vérifions : bougeons $a$ d'un écart $h$, divisons la hausse de $J$ par $h$. » Après : « Pour $J$ = $a$², la pente vaut 2 × $a$ : 6 en $a$ = 3. Vérifions : avançons $a$ d'un écart $h$ et divisons la hausse de $J$ par $h$. »
- Page 4, tableau (compréhension). Avant : colonne « J(3 + h) ». Après : « J en a = 3 + h ».
- Page 4, conclusion (compréhension ; « proches » retiré, faux pour h = 1, relecture D1 option B). Avant : « Ce rapport est la pente entre deux points proches. Quand $h$ rapetisse, il approche 6, la pente de la tangente. » Après : « Ce rapport est la pente entre deux points de la courbe. Plus $h$ est petit, plus il approche 6, la pente de la tangente. »
- Page 5, point 3 (cohérence : $J′$ n'apparaît plus page 4). Avant : « Pour $J$($a$) = $a$², $J′$($a$) = 2$a$ : en $a$ = 3, la pente vaut 6. » Après : « Pour $J$ = $a$², la pente vaut 2 × $a$ : en $a$ = 3, elle vaut 6. »
- Post, paragraphe 3 (compréhension). Avant : « … et à quelle vitesse, là où l'on se trouve. » Après : « … et à quelle vitesse, pour la valeur actuelle de ce réglage. »
- Post, paragraphe 4 (compréhension). Avant : « On n'a donc pas besoin d'essayer toutes les valeurs d'un réglage une par une. » Après : « Plutôt que d'essayer une à une toutes les valeurs d'un réglage, on lit donc la dérivée. »
- Post, paragraphe 5 (exactitude : la phrase du deuxième passage était fausse pour une pente nulle, relecture D6). Avant : « La dérivée ne donne pas le meilleur réglage d'un coup : elle indique dans quel sens bouger pour que le coût baisse. » Après : « Elle ne donne pas le meilleur réglage d'un coup : tant qu'elle n'est pas nulle, elle indique dans quel sens bouger pour que le coût baisse. »
- Page 4, tableau (vérification complète : page trop vide de 8 px). Cadre [920, 450] → [920, 480].
