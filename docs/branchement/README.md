# Branchement — schémas de câblage

Trois schémas SVG (imprimables, éditables au texte).

## [`options-comparees.svg`](options-comparees.svg)

Comparatif des 3 configurations (A sound system / B départ / C tournée) :
onduleurs, PV, cartes BMU, bus DC, budgets. Détail chiffré dans
[`../specs/2026-07-07-options-configurations.md`](../specs/2026-07-07-options-configurations.md).

![Options comparées](options-comparees.svg)

## [`branchement-48v-systeme.svg`](branchement-48v-systeme.svg)

Côté **DC** (option A) : packs 13s Li-ion à BMS → sous-cartes MOSFET 48 V
sur cartes mères BMU-v2-48v (4 voies : INA237 + 8× IRF5210 back-to-back)
→ bus 48 V (barres cuivre, fusible classe T 300 A, coupe-batterie,
précharge) → 2× MultiPlus-II 48/3000 en parallèle VE.Bus → 230 V AC.
Le MPPT SmartSolar 150/70 (2 strings PV 3×425 W) injecte sur le même bus.
Chaînage RJ45 isolé entre cartes, tête de bus ESP32 + I2C_repeater.

![Branchement système 48 V](branchement-48v-systeme.svg)

## [`branchement-ac-boitier.svg`](branchement-ac-boitier.svg)

Côté **AC** : reprise du boîtier 230 V existant (`boitier elec.qet` du
dossier NRJ Chargeur-cotek) : PowerCon TRUE ONE → inter. différentiel
40 A/30 mA → C16 → contacteur KM1 en inverseur de source. Avec les
MultiPlus-II le transfert devient interne : KM1 reste en bypass manuel,
et l'AC-in doit être limité à 16 A (VictronConnect) pour respecter le C16.

![Boîtier AC](branchement-ac-boitier.svg)
