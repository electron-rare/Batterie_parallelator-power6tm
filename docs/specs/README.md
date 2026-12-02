# Specs — notes de conception

| Document | Contenu |
|---|---|
| [`2026-07-07-power6tm-architecture.md`](2026-07-07-power6tm-architecture.md) | **Architecture générale** : cahier des charges (4–15 kWh, pics 10 kW), dimensionnement DC (275 A crête), choix onduleur, combinés MultiPlus/Xtender, chargeur secteur, chargeur PV MPPT, contrainte BMU (≥ 8 voies pour 10 kW, cas minimal), reste à faire |
| [`2026-07-07-options-configurations.md`](2026-07-07-options-configurations.md) | **Les 3 options détaillées** : A sound system 15 kWh/10 kW (2× MultiPlus-II parallèle), B départ 4 kWh évolutive, C budget tournée AliExpress — composition, limites, chemins d'évolution, budgets hors packs |

Aperçu des options :

![Options comparées](../branchement/options-comparees.svg)

## Références amont

Dépôt public [KXKM_Batterie_Parallelator](https://github.com/KomplexKapharnaum/KXKM_Batterie_Parallelator) :

- note de design `2026-07-05-bmu-48v-13s-variant-design.md` de la variante 48 V (fenêtre 39,0–54,6 V, IRF5210,
  clamp VGS, buck LM5164, carte mère BMU-v2-48v).
