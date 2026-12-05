# Batterie_parallelator-power6tm

> ## ⚠ Projet en développement — cartes jamais fabriquées ni testées
>
> Un [audit complet](docs/audit/2026-12-02-audit.md) (2026-12-02) a relevé
> 6 défauts bloquants sur les deux cartes BMU 48 V. Ils sont traités dans
> les fichiers KiCad depuis la v0.2, mais **aucune carte n'a été fabriquée
> ni testée**, et des points restent ouverts (audit, § 2). Toute commande
> à partir de ce dépôt est un prototype, à vos risques.

![Carte mère BMU-v2-48v, rendu 3D](hardware/img/rendus/BMU_v2_48v-blender-iso.jpg)

## De quoi s'agit-il ?

Un système énergie **48 V (13s)** pour sound system autonome, complémentaire
du dépôt public
[KXKM_Batterie_Parallelator](https://github.com/KomplexKapharnaum/KXKM_Batterie_Parallelator)
(GPL-3) :

- onduleur 230 V AC ;
- recharge double source (secteur **ou** photovoltaïque) ;
- schémas de branchement ;
- cartes BMU 48 V (KiCad) qui commutent et mesurent les packs en parallèle.

**Pour qui ?** Pour les personnes qui conçoivent ou étudient un banc de
batteries Li-ion 48 V à fort courant (spectacle, tournée, site isolé) et
veulent un point de départ documenté. Ce n'est pas un produit fini.

**État** : études d'architecture et de budget (matériel Victron à valider à
l'achat), conception KiCad des cartes **corrigée après audit (v0.2)**, aucune carte
fabriquée, aucun essai au banc.
Le **firmware** n'est pas dans ce dépôt : il est dans l'
[amont](https://github.com/KomplexKapharnaum/KXKM_Batterie_Parallelator).

## Contenu

| Document | Rôle |
|---|---|
| [`docs/audit/2026-12-02-audit.md`](docs/audit/2026-12-02-audit.md) | **Audit** : défauts bloquants des cartes, erreurs de documentation corrigées, limites |
| [`docs/specs/2026-07-07-power6tm-architecture.md`](docs/specs/2026-07-07-power6tm-architecture.md) | Architecture : choix onduleur, combinés MultiPlus/Xtender, chargeur secteur, chargeur PV MPPT, dimensionnement |
| [`docs/specs/2026-07-07-options-configurations.md`](docs/specs/2026-07-07-options-configurations.md) | Les 3 options détaillées (A sound system / B départ / C tournée) : composition, limites, budgets |
| [`docs/sourcing/comparatif-materiel.md`](docs/sourcing/comparatif-materiel.md) | Comparatif prix EU vs AliExpress + matériel compatible + budgets |
| [`docs/sourcing/couts-fabrication-cartes.md`](docs/sourcing/couts-fabrication-cartes.md) | Coûts de fabrication JLCPCB indicatifs : carte mère BMU + sous-carte MOSFET (par quantité) |
| [`docs/guides/adressage-cablage.md`](docs/guides/adressage-cablage.md) | Guide d'adressage (ponts de soudure) et de câblage des cartes BMU |
| [`docs/branchement/options-comparees.svg`](docs/branchement/options-comparees.svg) | Schéma comparatif des 3 options |
| [`docs/branchement/branchement-48v-systeme.svg`](docs/branchement/branchement-48v-systeme.svg) | Schéma de branchement DC : packs 13s → BMU → bus 48 V → onduleur/chargeurs |
| [`docs/branchement/branchement-ac-boitier.svg`](docs/branchement/branchement-ac-boitier.svg) | Schéma AC : boîtier 230 V existant (KM1 inverseur de source) |
| [`hardware/README.md`](hardware/README.md) | Cartes KiCad (mère 4 couches, sous-carte MOSFET) et **rendus 3D** (`hardware/img/rendus/`) |

Les modèles 3D STEP, GLB et FreeCAD sont joints à la release « v0.2 » :
[page des releases](https://github.com/electron-rare/Batterie_parallelator-power6tm/releases).

## Cahier des charges

Bancs de **4 à 15 kWh** en packs 13s Li-ion génériques à BMS intégré
(39,0–54,6 V), **pics 10 kW sur le 230 V** en usage sound system
(≈ 275 A crête sur le bus DC à 39 V).

## Architecture proposée

- **Onduleurs + chargeur + transfert : 2× Victron MultiPlus-II
  48/3000/35-32 en parallèle VE.Bus** — 4,8 kW continus, ≈ 11 kW crête,
  chargeur cumulé 70 A, redondance de tournée (remplace aussi la fonction
  KM1 du boîtier AC). Prix constaté fin 2026 : ≈ 560–640 € TTC l'unité.
- **Recharge PV : Victron SmartSolar MPPT 150/70** + 2 strings 3 × 425 W
  (2,55 kWc ≈ 8–11 kWh/j, soit environ 2/3 du banc de 15 kWh par jour),
  profil Li custom **absorption 54,6 V / float 54,0 V**.
- Packs commutés et mesurés par la BMU-v2-48v (INA237 + 8× IRF5210
  back-to-back par voie, ~15–20 A continus/voie, **estimation à valider au
  banc**). Les pics 10 kW demandent **au moins 8 voies fermées** (cas
  minimal) ; avec les 16 voies de l'option A : ≈ 17 A crête et ≈ 5 A continus
  par voie.
- Bus DC : fusible classe T **350 A** (crête de 2× MultiPlus-II ≈ 303 A à
  39 V), précharge externe 100 Ω/25 W.
- Config de départ 4 kWh évolutive (1× MP-II + 150/35) sans rien jeter.
  Budgets hors packs : option A ≈ 2 940 €, option B ≈ 1 630 €, option C
  ≈ 1 400–1 700 € (détail dans le sourcing).

![Options comparées](docs/branchement/options-comparees.svg)

![Branchement système 48 V](docs/branchement/branchement-48v-systeme.svg)

![Boîtier AC](docs/branchement/branchement-ac-boitier.svg)

## Statut

Proposition d'architecture — matériel à valider à l'achat, puis banc :
charge parallèle multi-packs (back-feed BMS), profil MPPT 54,6 V réel,
inrush onduleur → précharge définitive. Les cartes n'ont jamais été
fabriquées : un prototype reste à valider au banc (voir l'audit).

## Licences

- **Matériel** (`hardware/` : schémas, PCB, fichiers de fabrication) :
  [CERN-OHL-S-2.0](hardware/LICENSE) (SPDX : `CERN-OHL-S-2.0`).
- **Documentation** (`docs/`, `README.md`, schémas et images) :
  [CC-BY-SA-4.0](LICENSE) (SPDX : `CC-BY-SA-4.0`).
- **Code** : scripts de simulation de `sim/` sous `GPL-3.0-or-later`, comme
  tout firmware ou script ajouté ici (le firmware est dans l'amont, GPL-3).

Le dépôt amont `KXKM_Batterie_Parallelator` reste sous GPL-3.0.

## Avertissement sécurité

Un système 48 V à batteries lithium (13s, courants élevés) peut provoquer
des brûlures, un incendie ou une électrocution. Ces documents et fichiers
sont fournis **sans aucune garantie**, comme le précisent les licences.
Leur mise en œuvre est réservée à des personnes qualifiées, sous leur
seule responsabilité ; valider chaque étape au banc avant toute mise en
service.
