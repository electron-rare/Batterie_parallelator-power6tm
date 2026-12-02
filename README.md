# Batterie_parallelator-power6tm

Système énergie **48 V (13s)** complémentaire du
KXKM_Batterie_Parallelator :
onduleur 230 V AC, recharge double source (secteur **ou** photovoltaïque) et
schémas de branchement des cartes BMU 48 V.

## Contenu

| Document | Rôle |
|---|---|
| [`docs/specs/2026-07-07-power6tm-architecture.md`](docs/specs/2026-07-07-power6tm-architecture.md) | Architecture : choix onduleur, combinés MultiPlus/Xtender, chargeur secteur, chargeur PV MPPT, dimensionnement |
| [`docs/specs/2026-07-07-options-configurations.md`](docs/specs/2026-07-07-options-configurations.md) | Les 3 options détaillées (A sound system / B départ / C tournée) : composition, limites, budgets |
| [`docs/sourcing/comparatif-materiel.md`](docs/sourcing/comparatif-materiel.md) | Comparatif prix EU vs AliExpress + matériel compatible + budgets |
| [`docs/sourcing/couts-fabrication-cartes.md`](docs/sourcing/couts-fabrication-cartes.md) | Coûts de fabrication JLCPCB : carte mère BMU + sous-carte MOSFET (BOM réelles, par quantité) |
| [`docs/branchement/options-comparees.svg`](docs/branchement/options-comparees.svg) | Schéma comparatif des 3 options |
| [`docs/branchement/branchement-48v-systeme.svg`](docs/branchement/branchement-48v-systeme.svg) | Schéma de branchement DC : packs 13s → BMU → bus 48 V → onduleur/chargeurs |
| [`docs/branchement/branchement-ac-boitier.svg`](docs/branchement/branchement-ac-boitier.svg) | Schéma AC : boîtier 230 V existant (KM1 inverseur de source) |

## Cahier des charges

Bancs de **4 à 15 kWh** en packs 13s Li-ion génériques à BMS intégré
(39,0–54,6 V), **pics 10 kW sur le 230 V** en usage sound system
(≈ 275 A crête sur le bus DC à 39 V).

## Architecture retenue (proposition)

- **Onduleurs + chargeur + transfert : 2× Victron MultiPlus-II
  48/3000/35-32 en parallèle VE.Bus** — 4,8 kW continus, ≈ 11 kW crête,
  chargeur cumulé 70 A, redondance de tournée (remplace aussi la fonction
  KM1 du boîtier AC).
- **Recharge PV : Victron SmartSolar MPPT 150/70** + 2 strings 3 × 425 W
  (2,55 kWc), profil Li custom **absorption 54,6 V / float 54,0 V**.
- Packs commutés et mesurés par la BMU-v2-48v (INA237 + 8× IRF5210
  back-to-back par voie, ~15–20 A continus/voie) — **pics 10 kW : au moins
  8 voies fermées**.
- Config de départ 4 kWh évolutive (1× MP-II + 150/35) sans rien jeter —
  voir budgets dans le sourcing.

![Options comparées](docs/branchement/options-comparees.svg)

![Branchement système 48 V](docs/branchement/branchement-48v-systeme.svg)

![Boîtier AC](docs/branchement/branchement-ac-boitier.svg)

## Statut

Proposition d'architecture — matériel à valider à l'achat, puis banc :
charge parallèle multi-packs (back-feed BMS), profil MPPT 54,6 V réel,
inrush onduleur → précharge définitive.

## Licences

- **Matériel** (`hardware/` : schémas, PCB, fichiers de fabrication) :
  [CERN-OHL-S-2.0](hardware/LICENSE) (SPDX : `CERN-OHL-S-2.0`).
- **Documentation** (`docs/`, `README.md`, schémas et images) :
  [CC-BY-SA-4.0](LICENSE) (SPDX : `CC-BY-SA-4.0`).
- **Code** : aucun à ce jour. Tout firmware ou script ajouté sera sous
  `GPL-3.0-or-later`.

Le dépôt amont `KXKM_Batterie_Parallelator` reste sous GPL-3.0.

## Avertissement sécurité

Un système 48 V à batteries lithium (13s, courants élevés) peut provoquer
des brûlures, un incendie ou une électrocution. Ces documents et fichiers
sont fournis **sans aucune garantie**, comme le précisent les licences.
Leur mise en œuvre est réservée à des personnes qualifiées, sous leur
seule responsabilité ; valider chaque étape au banc avant toute mise en
service.
