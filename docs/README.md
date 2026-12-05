# power6tm — documentation

> ⚠ **Projet en développement — cartes jamais fabriquées ni testées**, voir l'[audit](audit/2026-12-02-audit.md) et sa suite (§ 1bis).

Système énergie 48 V (13s) : bancs 4–15 kWh, pics 10 kW sur le 230 V,
recharge secteur ou photovoltaïque. Voir le [README racine](../README.md)
pour la vue d'ensemble.

## Arborescence

| Dossier | Contenu |
|---|---|
| [`specs/`](specs/) | Notes de conception : architecture générale, détail des 3 options de configuration |
| [`sourcing/`](sourcing/) | Prix et approvisionnement : matériel énergie (EU vs AliExpress), coûts de fabrication des cartes BMU |
| [`branchement/`](branchement/) | Schémas de branchement (SVG) : système DC 48 V, boîtier AC, comparatif des options |
| [`guides/`](guides/) | Guide d'adressage et de câblage des cartes BMU, plan des ponts de soudure |
| [`audit/`](audit/) | Audit du 2026-12-02 : défauts bloquants des cartes, erreurs de doc corrigées |

## Lecture rapide

1. Commencer par le **comparatif des options** :

   ![Options comparées](branchement/options-comparees.svg)

2. Puis le **schéma système** de l'option cible (A) :

   ![Branchement système 48 V](branchement/branchement-48v-systeme.svg)

3. Les budgets et le détail matériel sont dans
   [`sourcing/comparatif-materiel.md`](sourcing/comparatif-materiel.md) et
   [`sourcing/couts-fabrication-cartes.md`](sourcing/couts-fabrication-cartes.md).

## Projet amont

Les cartes BMU (mère + sous-carte MOSFET 48 V) et le firmware sont dans le
dépôt public
[KXKM_Batterie_Parallelator](https://github.com/KomplexKapharnaum/KXKM_Batterie_Parallelator)
(`hardware/pcb-bmu-v2/`, GPL-3).
