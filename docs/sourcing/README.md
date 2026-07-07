# Sourcing — prix et approvisionnement

| Document | Contenu |
|---|---|
| [`comparatif-materiel.md`](comparatif-materiel.md) | **Matériel énergie** : onduleurs, combinés MultiPlus-II/Quattro/Xtender, chargeurs secteur, MPPT, panneaux, protection/connectique DC — prix EU vs AliExpress + les 3 budgets système |
| [`couts-fabrication-cartes.md`](couts-fabrication-cartes.md) | **Fabrication des cartes** (JLCPCB, BOM KiCad réelles) : sous-carte MOSFET 48 V (~10/7,3/5,5 €/carte en qté 5/10/30) et carte mère BMU-v2-48v (~47/40/35 €) + besoin en cartes par option |

## Chiffres clés

| | Option A (15 kWh/10 kW) | Option B (4 kWh) | Option C (tournée) |
|---|---|---|---|
| Énergie (Victron/PV…) | ≈ 3 380 € | ≈ 1 740 € | ≈ 1 100–1 400 € |
| Cartes BMU (fab) | ≈ 355 € | ≈ 285 € | ≈ 285 € |
| **Total hors packs** | **≈ 3 800 €** | **≈ 2 030 €** | **≈ 1 400–1 700 €** |

Composant le plus cher de la sous-carte : IRF5210 (LCSC C2622) à **0,46 $**
— les 8 FET d'une voie coûtent moins de 4 $. Points de vigilance carte
mère : stock INA237 (repli INA238), transfo VPT85BB-01A hors catalogue
JLC (pose main ou consigne).

Fichiers de fabrication de la sous-carte (gerbers + BOM + CPL) :
[`hardware/pcb-bmu-v2/BMU_switch_mosfet_48v/jlcpcb/`](https://git.saillant.cc/electron/KXKM_Batterie_Parallelator/src/branch/main/hardware/pcb-bmu-v2/BMU_switch_mosfet_48v/jlcpcb)
dans le repo KXKM_Batterie_Parallelator.
