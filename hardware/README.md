# Hardware — cartes BMU 48 V (KiCad 10)

> ⚠ **Projet en développement — ne pas fabriquer.** Ni la carte mère ni la
> sous-carte ne sont fabricables en l'état : voir l'
> [audit du 2026-12-02](../docs/audit/2026-12-02-audit.md) (défauts A1–A6).
> Les dossiers `jlcpcb/` sont des exports de travail, pas des fichiers
> prêts pour commande.

Copies de travail des designs 48 V, issues du dépôt amont
[KXKM_Batterie_Parallelator](https://github.com/KomplexKapharnaum/KXKM_Batterie_Parallelator)
(`hardware/pcb-bmu-v2/`, source de vérité pour l'historique de conception).
Le firmware est dans cet amont, pas ici.
Coûts de fabrication (indicatifs) : [`../docs/sourcing/couts-fabrication-cartes.md`](../docs/sourcing/couts-fabrication-cartes.md).

## [`BMU_switch_mosfet_48v/`](BMU_switch_mosfet_48v/) — sous-carte de commutation

38,0 × 85,5 mm · 2 couches · rev 0.2-draft. 8× IRF5210 (P-FET 100 V, D2PAK)
en back-to-back : blocage bidirectionnel d'une voie de pack, clamp VGS
zener 12 V + R série 15 k, commande MMBTA42 (300 V).

Points de l'audit : R6/R7 (≈ 120 mW) remplacées par une 0402 anti-surge
200 mW (R6, coincée entre un trou et le bord) et une 1206 250 mW (R7)
(A5) ; pastilles de drain trop proches des trous de fixation, **vis nylon
obligatoires** (A6).

| Schéma | PCB (3D) |
|---|---|
| ![Schéma sous-carte 48 V](img/sch-48v.jpg) | ![Sous-carte 48 V](img/pcb48-iso.jpg) |

## [`BMU-v2-48v/`](BMU-v2-48v/) — carte mère 4 voies, variante 48 V

170 × 100 mm · **4 couches** · basée sur le PCB de production BMU v2.
4 voies : INA237 (mode commun 85 V) + shunt 2 mΩ 5 W + réceptacle de
sous-carte MOSFET. Chaînage RJ45, ISO1540 + VPS8505/VPT85BB pour la logique
locale, **buck 100 V LM5163/LM5164** (48 V → 5 V ; LM5163QDDARQ1 au BOM) intégré au schéma racine et
routé dans le coin alim (remplace le MCP16331, Vin max 50 V).

Schéma aligné sur le PCB de production (J1 = barrette 4 points sur le bus
local, RJ45 J2/J4 en parallèle, pas de TCA9517) ; gerbers 4 couches
(In1/In2) régénérés. Points encore ouverts : voir l'[audit](../docs/audit/2026-12-02-audit.md).

**J3 est un cavalier « Manual ON »**, pas une alimentation : fermé, il force
la fermeture des 4 voies et désactive tout contrôle par le firmware
(même sur surintensité). Voir [le guide de câblage](../docs/guides/adressage-cablage.md).

| Cellule buck LM5163/LM5164 | Coin buck routé (3D) |
|---|---|
| ![Cellule buck 100 V](img/power-48v.jpg) | ![Coin buck carte mère](img/mb48-corner.jpg) |

## Rendus 3D

Rendus de la release « v0.1-audit », faits **avant** l'alignement du
schéma, des fentes et des plots RJ45 : à refaire pour la v0.2. Un rendu
n'est pas une preuve d'assemblage.

Carte mère `BMU-v2-48v` :

![Carte mère, vue Blender](img/rendus/BMU_v2_48v-blender-iso.jpg)

| Dessus (KiCad) | Dessous (KiCad) |
|---|---|
| ![Carte mère, dessus](img/rendus/BMU_v2_48v-top.jpg) | ![Carte mère, dessous](img/rendus/BMU_v2_48v-bottom.jpg) |

Sous-carte `BMU_switch_mosfet_48v` :

![Sous-carte, vue Blender](img/rendus/BMU_switch_mosfet_48v-blender-iso.jpg)

| Dessus (KiCad) | Dessous (KiCad) |
|---|---|
| ![Sous-carte, dessus](img/rendus/BMU_switch_mosfet_48v-top.jpg) | ![Sous-carte, dessous](img/rendus/BMU_switch_mosfet_48v-bottom.jpg) |

Les modèles 3D **STEP, GLB et FreeCAD (`.FCStd`)** ne sont pas dans git : ils
sont joints à la release « v0.1-audit » de la
[page des releases](https://github.com/electron-rare/Batterie_parallelator-power6tm/releases).

Trois modèles 3D sont des **gabarits de forme**, pas les vrais composants :
INA237 (MSOP-10 pour VSSOP-10), L1 (bloc 10,4 × 10,4 × 4,8 mm) et MMBTA42
(SOT-23 générique KiCad).

## [`power_48v.kicad_sch`](power_48v.kicad_sch) — cellule buck de référence

Feuille KiCad de la cellule LM5164DDAR 5,0 V / 202 kHz (RON 61,9 k,
L 100 µH, FB 316 k/100 k, réseau ripple type 3, CIN 2× 2,2 µF/100 V).
Elle **n'est pas identique** à la cellule de la carte mère : la masse y est
séparée et le VPS8505 est inclus. À adapter avant réutilisation.

## Conventions

- KiCad 10 ; fichiers locaux (`*.kicad_prl`, `*.lck`, `*-backups/`)
  exclus par le `.gitignore`.
- Export fab : `kicad-cli pcb export gerbers … --no-x2 --no-netlist
  --subtract-soldermask` + `export drill --excellon-separate-th
  --generate-map`. Pour la carte mère, exporter aussi les couches In1 et In2.
