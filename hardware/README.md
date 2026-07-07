# Hardware — cartes BMU 48 V (KiCad 10)

Copies de travail des designs 48 V, issues du repo amont
[KXKM_Batterie_Parallelator](https://git.saillant.cc/electron/KXKM_Batterie_Parallelator/src/branch/main/hardware/pcb-bmu-v2)
(`hardware/pcb-bmu-v2/`, source de vérité pour l'historique de conception).
Coûts de fabrication : [`../docs/sourcing/couts-fabrication-cartes.md`](../docs/sourcing/couts-fabrication-cartes.md).

## [`BMU_switch_mosfet_48v/`](BMU_switch_mosfet_48v/) — sous-carte de commutation

38,0 × 85,5 mm · 2 couches · rev 0.2-draft · DRC = baseline, 0 pad non
connecté. 8× IRF5210 (P-FET 100 V, D2PAK) en back-to-back — blocage
bidirectionnel d'une voie de pack, clamp VGS zener 12 V + R série 15 k,
commande MMBTA42 (300 V).

**Fichiers de fabrication prêts** : [`jlcpcb/gerber/`](BMU_switch_mosfet_48v/jlcpcb/gerber/)
(11 gerbers Protel + perçage Excellon PTH/NPTH, dates UTC, contenu anonyme)
et [`jlcpcb/assembly/`](BMU_switch_mosfet_48v/jlcpcb/assembly/) (BOM 7 réfs
LCSC + CPL 21 placements, U1 exclu volontairement).

| Schéma | PCB (3D) |
|---|---|
| ![Schéma sous-carte 48 V](img/sch-48v.jpg) | ![Sous-carte 48 V](img/pcb48-iso.jpg) |

## [`BMU-v2-48v/`](BMU-v2-48v/) — carte mère 4 voies, variante 48 V

170 × 100 mm · 2 couches · basée sur le PCB de production BMU v2.
4 voies : INA237 (mode commun 85 V) + shunt 2 mΩ 5 W + réceptacle de
sous-carte MOSFET. Isolation par carte (ISO1540 + VPS8505/VPT85BB),
chaînage RJ45, **buck 100 V LM5164** (48 V → 5 V) intégré au schéma racine
et routé dans le coin alim (remplace le MCP16331, Vin max 50 V).
ERC/DRC = baseline (351 vs 352 / 22 violations héritées), 0 non connecté.

**Fichiers de fabrication prêts** (rev A, post-revue routage) :
[`jlcpcb/gerber/`](BMU-v2-48v/jlcpcb/gerber/) +
[`jlcpcb/assembly/`](BMU-v2-48v/jlcpcb/assembly/) — 12 réfs BOM sans LCSC
à matcher au devis.

| Cellule buck LM5164 | Coin buck routé (3D) |
|---|---|
| ![Cellule buck 100 V](img/power-48v.jpg) | ![Coin buck carte mère](img/mb48-corner.jpg) |

## [`power_48v.kicad_sch`](power_48v.kicad_sch) — cellule buck autonome

Feuille KiCad indépendante de la cellule LM5164DDAR 5,0 V / 202 kHz
(RON 61,9 k, L 100 µH, FB 316 k/100 k, réseau ripple type 3, CIN
2× 2,2 µF/100 V) — la même que celle intégrée dans la carte mère,
réutilisable dans d'autres designs.

## Conventions

- KiCad 10 ; fichiers locaux (`*.kicad_prl`, `*.lck`, `*-backups/`)
  exclus par le `.gitignore`.
- Export fab : `kicad-cli pcb export gerbers … --no-x2 --no-netlist
  --subtract-soldermask` + `export drill --excellon-separate-th
  --generate-map` (cf. jeux existants de la sous-carte).
