# power6tm — les trois options de configuration

**Date** : 2026-07-07 · Détail des trois configurations proposées dans la
note d'architecture, avec leur composition exacte, leurs limites et leur
budget complet (énergie + fabrication des cartes BMU, **packs non compris**
— à chiffrer une fois le pack 13s de référence choisi).

Schéma comparatif : [`options-comparees.svg`](../branchement/options-comparees.svg).
Schéma détaillé (option A) : [`branchement-48v-systeme.svg`](../branchement/branchement-48v-systeme.svg).

> ⚠ Les cartes BMU n'ont jamais été fabriquées ni testées : voir l'[audit](../audit/2026-12-02-audit.md).
> Les budgets ci-dessous sont indicatifs (prix MultiPlus-II revalidés fin 2026).

## Option A — « Sound system » 15 kWh / pics 10 kW (cible)

| Bloc | Choix | Rôle |
|---|---|---|
| Onduleurs/chargeur | **2× MultiPlus-II 48/3000/35-32** parallèle VE.Bus | 4,8 kW cont / ≈ 11 kW crête ; chargeur secteur 70 A ; transfert AC intégré ; **redondance** (1 seul = 5,5 kW crête) |
| PV | **SmartSolar 150/70** + 2 strings 3 × 425 W (2,55 kWc) | ≈ 8–11 kWh/j, soit environ 2/3 du banc par jour (≈ 4 kWc pour 15 kWh en une journée) |
| BMU | **4 cartes mères + 16 sous-cartes MOSFET 48 V** | 16 voies : pics 10 kW ≈ 17 A/voie en crête, ≈ 5 A en continu ✓ (34 A / 10 A = cas minimal de 8 voies) |
| Bus DC | Fusible classe T 350 A + coupe-batterie 400 A + 70 mm² + barres cuivre + précharge | 275 A crête à 39 V (≈ 303 A pour 2× MultiPlus-II) |
| AC | Boîtier existant, KM1 en bypass ; AC-in limité 16 A (VictronConnect) | C16 conservé ; 16 A AC-in ≈ 64 A DC de charge au maximum |

**Budget** : énergie ≈ 2 580 € + cartes ≈ 355 € (+port/TVA) ≈ **2 940 €**
hors packs (MultiPlus-II ≈ 560–640 € TTC l'unité, constaté fin 2026).
Supervision : Cerbo GX conseillé (VE.Bus ×2 + VE.Direct) — + ~250 €
optionnel, sinon passerelle VE.Direct → InfluxDB existante.

**Limites** : poids/volume (2 boîtiers de 19 kg + champ PV) ; configuration
parallèle VE.Bus à faire une fois au banc (VEConfigure/MK3).

## Option B — Départ 4 kWh / pics ≤ 5 kW, évolutive vers A

| Bloc | Choix | Rôle |
|---|---|---|
| Onduleur/chargeur | **1× MultiPlus-II 48/3000/35-32** | 2,4 kW cont / 5,5 kW crête ; chargeur 35 A |
| PV | **SmartSolar 150/35** + 1 string 3 × 425 W (1,3 kWc) | recharge 4 kWh en ~1 journée |
| BMU | **1 carte mère + 4 sous-cartes** | 4 voies : ~15 A continus, pics ~35 A courts → **plafonner la sono à ≈ 4–5 kW** |
| Bus DC | Fusible MEGA 150 A + coupe-batterie 300 A + 35 mm² + précharge | ≈ 140–152 A crête à 39 V (un MEGA 125 A serait sous la crête) |

**Budget** : énergie ≈ 1 340 € + cartes ≈ 285 € ≈ **1 630 €** hors packs.

**Évolution B → A sans rien jeter** : + 1 MultiPlus-II (parallèle VE.Bus),
+ 1 SmartSolar (ou remplacement 150/70), + 1 string PV, + 3 cartes mères
(déjà dans le run de 5) + 12 sous-cartes (+11 avec la réserve du run de 5),
redimensionner fusible/câble bus.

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
   préréglages « lithium » usine sont du LiFePO4 16s : 56,8 V pour un
   SmartSolar Victron, jusqu'à 58,4 V sur les génériques — destructeur sur
   du 13s NMC) ;
2. THD réel sous charge sono (amplis classe D sensibles) ;
3. tenue thermique aux crêtes répétées (ventilation bruyante) ;
4. pas de mode parallèle ni de télémétrie exploitable.

## Récapitulatif

| | A — 15 kWh/10 kW | B — 4 kWh départ | C — tournée |
|---|---|---|---|
| Pics 230 V | ≈ 11 kW ✓ | 5,5 kW | ~10 kW annoncés ⚠ |
| Continu | 4,8 kW | 2,4 kW | ~3–5 kW |
| Charge secteur | 70 A (15 kWh/4,5 h) | 35 A | 60–100 A annoncés |
| Charge PV | 70 A / 2,55 kWc (≈ 8–11 kWh/j) | 35 A / 1,3 kWc | intégrée |
| Voies BMU | 16 | 4 | 4 |
| Redondance | oui (2 boîtiers) | non | non |
| Budget hors packs | ≈ 2 940 € | ≈ 1 630 € | ≈ 1 400–1 700 € |
| Usage | spectacle autonome complet | proto + petits shows | dépannage surveillé |
