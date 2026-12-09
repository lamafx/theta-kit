# Passation de la nuit du 14/11 (session pilote → theta-kit-b5)

Plus aucun agent ne tourne de ce côté. Les notes « carrousel / post » sont celles de `serie/comprehension.py`.

## Épisodes

| Nº | Fait | Notes | Reste | Git |
| --- | --- | --- | --- | --- |
| 03 | Réécrit (1 passage), relecture et compréhension refaites, PDF refait | 8,92 / 8,88 | Relecture par l'utilisateur, D1 à D3, puis « relu » **avant lundi 17/11 à 8 h 30** | commit ca181c9, poussé (racine 78741d9) |
| 04 | Réécrit (1 passage), PDF refait | 8,75 / 8,75 | D1 appliquée ensuite par theta-kit-b5 ; D2 à D5 ; « relu » | commit c5c5d7e, poussé (racine 9dc1e5a). L'application de D1 (`contenu/04.yaml`, `sortie/04/`) n'est **pas commitée** |
| 05 | Réécrit 3 fois, **sous le seuil** : arrêté | 8,08 / 8,0 | Choix de l'utilisateur, A / B / C, à la fin de `sortie/05/relecture.md` (A recommandée : alléger la page 4, puis une nouvelle passe). `publier/05/` est l'ancien | **Rien de commité** : `contenu/05.yaml`, `sortie/05/`, `sources/05/` |
| 06 | Réécrit (3 passages), PDF refait | 8,5 / 8,75 | D1 à D6 ; « relu ». Fiche `banque/episodes/06-*.yaml` modifiée (phrase de transition) | commit 4cecb79, **pas poussé** |
| 07 à 10 | Notés seulement | 07 : 7,4 / 6,0 · 08 : 8,2 / 6,5 · 09 : 8,0 / 6,9 · 10 : 7,7 / 6,5 | Réécriture (consigne : scratchpad `consigne-reecriture.md` de la session pilote, ou `.claude/skills/corriger` + étape 7 bis). Ils sont déjà repassés à « généré » (`serie etat --maj`) | `sortie/NN/comprehension.yaml` **non commités** |
| 11 | Produit jusqu'à la publication | 8,67 / 8,62 | D1 à D6, puis « relu » | commit c56ae70, poussé |
| 12 | Réécrit (1 passage), PDF refait | 8,58 / 8,88 | D1 à D7, puis « relu » | commit cd1498d, poussé |
| 13 | Produit (3 passages de compréhension) | 8,58 / 8,63 | D1 à D3, puis « relu » | commit 2120f24, poussé |
| 14 | Produit (2 passages) | 8,67 / 8,75 | D1 à D7 (D7 contredite par l'agent : les extraits sont dans « Page Summary ») ; « relu » | commit bde1465, **pas poussé** |
| 15 à 20 | Rien | — | Production | — |

## Session de design

Pas rouverte cette nuit : `.session-design` est absent ; la session nº 4 (formes et couvertures 13 à 20) est close depuis le 12/11 (fa4cc9c).
Points de gabarit signalés par les relecteurs, **non inscrits** dans AMBIGUITES.md :
- 11 D6 : l'indice de ∇ touche J, et le pointillé barre « écart » ;
- 12 D7 : « Vérifiez-vous » touche presque le point 03 ;
- 13 D3 : étiquette d'axe traversée par une ellipse ;
- 14 D2 et D6 : nouveaux points décalés d'un demi-pas, courbe de degré 15 sur l'étiquette « MSE » ;
- 04 D3 et D5 : coude du robot sur le « g » de la couverture A, étiquette « b change » sur la droite.

## Admin

Le bouton « Passer à relu » est ajouté à côté du PDF de chaque fiche (racine e0221e9, poussé). Il est grisé tant qu'une étape manque, et il en affiche la raison.

## Attention

`etat.yaml` porte les états de tous ces épisodes. La racine theta-kit suit les mêmes fichiers que serie-ml : pour la pousser, ajoutez les chemins un par un, sans `git add serie-ml`, sinon le travail en cours part avec.
