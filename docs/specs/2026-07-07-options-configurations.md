# power6tm — les trois options de configuration

**Date** : 2026-07-07 · Détail des trois configurations proposées dans la
note d'architecture, avec leur composition exacte, leurs limites et leur
budget complet (énergie + fabrication des cartes BMU, **packs non compris**
— à chiffrer une fois le pack 13s de référence choisi).

Schéma comparatif : `docs/branchement/options-comparees.svg`.
Schéma détaillé (option A) : `docs/branchement/branchement-48v-systeme.svg`.

## Option A — « Sound system » 15 kWh / pics 10 kW ✅ cible

| Bloc | Choix | Rôle |
|---|---|---|
| Onduleurs/chargeur | **2× MultiPlus-II 48/3000/35-32** parallèle VE.Bus | 4,8 kW cont / ≈ 11 kW crête ; chargeur secteur 70 A ; transfert AC intégré ; **redondance** (1 seul = 5,5 kW crête) |
| PV | **SmartSolar 150/70** + 2 strings 3 × 425 W (2,55 kWc) | recharge 15 kWh en ~1 journée solaire |
| BMU | **4 cartes mères + 16 sous-cartes MOSFET 48 V** | 16 voies : pics 10 kW = ~34 A/voie crête, ~10 A continus ✓ |
| Bus DC | Fusible classe T 300 A + coupe-batterie 400 A + 70 mm² + barres cuivre + précharge | 275 A crête à 39 V |
| AC | Boîtier existant, KM1 en bypass ; AC-in limité 16 A (VictronConnect) | C16 conservé |

**Budget** : énergie ≈ 3 380 € + cartes ≈ 355 € (+port/TVA) ≈ **3 800 €**
hors packs. Supervision : Cerbo GX conseillé (VE.Bus ×2 + VE.Direct) —
+ ~250 € optionnel, sinon passerelle `kxkm_Ve.direct` existante.

**Limites** : poids/volume (2 boîtiers de 19 kg + champ PV) ; configuration
parallèle VE.Bus à faire une fois au banc (VEConfigure/MK3).

## Option B — Départ 4 kWh / pics ≤ 5 kW, évolutive vers A

| Bloc | Choix | Rôle |
|---|---|---|
| Onduleur/chargeur | **1× MultiPlus-II 48/3000/35-32** | 2,4 kW cont / 5,5 kW crête ; chargeur 35 A |
| PV | **SmartSolar 150/35** + 1 string 3 × 425 W (1,3 kWc) | recharge 4 kWh en ~1 journée |
| BMU | **1 carte mère + 4 sous-cartes** | 4 voies : ~15 A continus, pics ~35 A courts → **plafonner la sono à ≈ 4–5 kW** |
| Bus DC | Fusible MEGA 125 A + coupe-batterie 300 A + 35 mm² + précharge | ~140 A crête à 39 V |

**Budget** : énergie ≈ 1 740 € + cartes ≈ 285 € ≈ **2 030 €** hors packs.

**Évolution B → A sans rien jeter** : + 1 MultiPlus-II (parallèle VE.Bus),
+ 1 SmartSolar (ou remplacement 150/70), + 1 string PV, + 3 cartes mères
(déjà dans le run de 5) + 16 sous-cartes, redimensionner fusible/câble bus.

## Option C — Budget tournée (AliExpress)

| Bloc | Choix | Rôle |
|---|---|---|
| Tout-en-un | **Hybride 6 kW 48 V** (PowMr et clones, onduleur + chargeur + MPPT intégrés) | ~5 kW cont / ~10 kW crête annoncés (compter la moitié en fiable) |
| PV | Directement sur le MPPT intégré (souvent 60–150 V / 60 A max) | 1–2 strings selon modèle |
| BMU | 1 carte mère + 4 sous-cartes (comme B) | idem B |
| Bus DC | comme B | |

**Budget** : ≈ 1 100–1 400 € + cartes ≈ 285 € ≈ **1 400–1 700 €** hors packs.

**Réserves** (à valider AU BANC avant tout usage sans surveillance) :

1. réglage de la tension d'absorption **précisément à 54,6 V** (les
   préréglages « lithium » usine sont du LiFePO4 16s à 57,6–58,4 V —
   destructeur sur du 13s NMC) ;
2. THD réel sous charge sono (amplis classe D sensibles) ;
3. tenue thermique aux crêtes répétées (ventilation bruyante) ;
4. pas de mode parallèle ni de télémétrie exploitable.

## Récapitulatif

| | A — 15 kWh/10 kW | B — 4 kWh départ | C — tournée |
|---|---|---|---|
| Pics 230 V | ≈ 11 kW ✓ | 5,5 kW | ~10 kW annoncés ⚠ |
| Continu | 4,8 kW | 2,4 kW | ~3–5 kW |
| Charge secteur | 70 A (15 kWh/4,5 h) | 35 A | 60–100 A annoncés |
| Charge PV | 70 A / 2,55 kWc | 35 A / 1,3 kWc | intégrée |
| Voies BMU | 16 | 4 | 4 |
| Redondance | oui (2 boîtiers) | non | non |
| Budget hors packs | ≈ 3 800 € | ≈ 2 030 € | ≈ 1 400–1 700 € |
| Usage | spectacle autonome complet | proto + petits shows | dépannage surveillé |
