# Batterie_parallelator-power6tm

Système énergie **48 V (13s)** complémentaire du
[KXKM_Batterie_Parallelator](https://git.saillant.cc/electron/KXKM_Batterie_Parallelator) :
onduleur 230 V AC, recharge double source (secteur **ou** photovoltaïque) et
schémas de branchement des cartes BMU 48 V.

## Contenu

| Document | Rôle |
|---|---|
| [`docs/specs/2026-07-07-power6tm-architecture.md`](docs/specs/2026-07-07-power6tm-architecture.md) | Architecture : choix onduleur, combinés MultiPlus/Xtender, chargeur secteur, chargeur PV MPPT, dimensionnement |
| [`docs/sourcing/comparatif-materiel.md`](docs/sourcing/comparatif-materiel.md) | Comparatif prix EU vs AliExpress + matériel compatible + budgets |
| [`docs/branchement/branchement-48v-systeme.svg`](docs/branchement/branchement-48v-systeme.svg) | Schéma de branchement DC : packs 13s → BMU → bus 48 V → onduleur/chargeurs |
| [`docs/branchement/branchement-ac-boitier.svg`](docs/branchement/branchement-ac-boitier.svg) | Schéma AC : boîtier 230 V existant (KM1 inverseur de source) |

## Architecture retenue (proposition)

- **Onduleur + chargeur + transfert : Victron MultiPlus 48/1200/13-16**
  (option combinée — remplace la paire Cotek SK-700-248 + Mean Well
  NPB-750-48 et la fonction KM1 du boîtier AC).
- **Recharge PV : Victron SmartSolar MPPT 150/35** + string 3 × 425 W,
  profil Li custom **absorption 54,6 V / float 54,0 V**.
- Packs **13s Li-ion génériques à BMS intégré** (39,0–54,6 V), commutés et
  mesurés par la BMU-v2-48v (INA237 + 8× IRF5210 back-to-back par voie).

![Branchement système 48 V](docs/branchement/branchement-48v-systeme.svg)

![Boîtier AC](docs/branchement/branchement-ac-boitier.svg)

## Statut

Proposition d'architecture — matériel à valider à l'achat, puis banc :
charge parallèle multi-packs (back-feed BMS), profil MPPT 54,6 V réel,
inrush onduleur → précharge définitive.
