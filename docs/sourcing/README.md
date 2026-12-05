# Sourcing — prix et approvisionnement

| Document | Contenu |
|---|---|
| [`comparatif-materiel.md`](comparatif-materiel.md) | **Matériel énergie** : onduleurs, combinés MultiPlus-II/Quattro/Xtender, chargeurs secteur, MPPT, panneaux, protection/connectique DC — prix EU vs AliExpress + les 3 budgets système |
| [`couts-fabrication-cartes.md`](couts-fabrication-cartes.md) | **Fabrication des cartes** (JLCPCB, BOM KiCad réelles) : sous-carte MOSFET 48 V (~10/7,3/5,5 €/carte en qté 5/10/30) et carte mère BMU-v2-48v (~47/40/35 €) + besoin en cartes par option |

## Chiffres clés

| | Option A (15 kWh/10 kW) | Option B (4 kWh) | Option C (tournée) |
|---|---|---|---|
| Énergie (Victron/PV…) | ≈ 2 580 € | ≈ 1 340 € | ≈ 1 100–1 400 € |
| Cartes BMU (fab) | ≈ 355 € | ≈ 285 € | ≈ 285 € |
| **Total hors packs** | **≈ 2 940 €** | **≈ 1 630 €** | **≈ 1 400–1 700 €** |

MultiPlus-II 48/3000 : ≈ 560–640 € TTC l'unité (constaté fin 2026).

Composant le plus cher de la sous-carte : IRF5210 (LCSC C2622) à **0,46 $**
— les 8 FET d'une voie coûtent moins de 4 $. ⚠ Aux petites quantités, les
prix IRF5210 et INA237 sont sous-estimés de **+25 à 40 %**. Points de
vigilance carte mère : stock INA237 (repli INA238), transfo VPT85BB-01A
(fabricant VPSC, listé chez JLCPCB/LCSC sous C2875071 : stock et
assemblage à vérifier au devis).

⚠ Les chiffrages portent sur des cartes **jamais fabriquées ni testées**
(voir l'[audit](../audit/2026-12-02-audit.md)) ; la carte mère est à 4
couches, pas 2.

Les dossiers `jlcpcb/` du dépôt ne sont **pas prêts pour commande**
(gerbers In1/In2 de la carte mère absents, BOM désynchronisée du PCB).
