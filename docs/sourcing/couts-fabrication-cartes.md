# power6tm — coûts de fabrication des cartes (JLCPCB)

**Date** : 2026-07-07 · Estimations **hors port (~15–30 $/commande) et hors
TVA/douane (~20 % à l'import)**, barème JLCPCB économique 2 couches HASL +
assemblage SMT économique. Le devis en ligne JLCPCB fait foi.

> ⚠ **Ne pas commander sur ces fichiers.** Les deux cartes ne sont pas
> fabricables en l'état (voir l'[audit](../audit/2026-12-02-audit.md)). La
> carte mère est à **4 couches** : le barème 2 couches de la section 1 ne
> s'applique qu'à la sous-carte. Le BOM de la carte mère (37 lignes JLCPCB, toutes
> avec une référence LCSC, hors traversants soudés à la main) et son CPL
> (91 placements) ont été refaits sur la branche `fix/schematic-audit`. Les prix IRF5210 et INA237 sont
> sous-estimés de **+25 à 40 %** aux petites quantités.

## 1. Sous-carte MOSFET 48 V (`BMU_switch_mosfet_48v`)

38,0 × 85,5 mm · 2 couches · 19 placements SMT + 3 connecteurs TH.
R6/R7 (15 kΩ) dissipent ≈ 120 mW à 54,6 V (défaut A5 de l'audit) : R6
passe en 0402 anti-surge 200 mW, R7 en 1206 250 mW.

### Composants (par carte)

| Réf. | Composant | LCSC | Qté | PU $ | Total $ |
|---|---|---|---|---|---|
| Q2–Q5, Q7–Q10 | IRF5210STRLPBF (P-FET 100 V, D2PAK) | C2622 | 8 | 0,46 | 3,68 |
| Q1, Q11 | MMBTA42 (NPN 300 V) | C8515 | 2 | 0,01 | 0,02 |
| D1, D2 | BZT52C12 (zener 12 V) | C43491 | 2 | 0,01 | 0,02 |
| R1–R5 | 10 K 1 % 0603 | C25804 | 5 | 0,001 | 0,01 |
| R6 | 15 K 1 % 0402 200 mW (ERJ-PA2F1502X) | C543001 | 1 | 0,02 | 0,02 |
| R7 | 15 K 1 % 1206 250 mW (1RC1206F1502) | C54532707 | 1 | 0,01 | 0,01 |
| U1 | Header 2P 2,54 | C32713268 | 1 | 0,03 | 0,03 |
| U2, U3 | IDC 2×5 2,54 | C7501191 | 2 | 0,25 | 0,50 |
| **Total composants** | | | | | **≈ 4,3 $** |

### Coût par quantité (PCB + assemblage SMT + composants)

Hypothèses : setup + pochoir ≈ 15 $/commande, ~4 références « Extended »
× 3 $, pose ≈ 0,7 $/carte, connecteurs TH soudés à la main (30 min/lot).

| Qté | PCB | Frais fixes asm. | Composants + pose | **Total** | **€/carte** |
|---|---|---|---|---|---|
| 5 | ≈ 4 $ | ≈ 27 $ | ≈ 23 $ | **≈ 54 $** | **≈ 10 €** |
| 10 | ≈ 6 $ | ≈ 27 $ | ≈ 46 $ | **≈ 79 $** | **≈ 7,3 €** |
| 30 | ≈ 13 $ | ≈ 27 $ | ≈ 137 $ | **≈ 177 $** | **≈ 5,5 €** |

## 2. Carte mère BMU-v2-48v

170 × 100 mm · **4 couches** · 91 lignes au CPL (CMS + RJ45 et borniers) + connectique TH
(2× RJ45, 8× embases IDC 10P femelles, borniers, headers).

### Composants principaux (par carte, BOM KiCad réelle — 41 lignes groupées)

| Réf. | Composant | Qté | PU $ est. | Total $ | Note |
|---|---|---|---|---|---|
| U1–U3, U7 | INA237AIDGSR (VSSOP-10) | 4 | 1,20 | 4,80 | Cat. JLC C2864837 — stock à vérifier |
| R1, R8, R46, R47 | Shunt HOVB4026 2 mΩ 5 W 1 % | 4 | 1,20 | 4,80 | |
| U8 | ISO1540DR (isolateur I2C) | 1 | 1,40 | 1,40 | |
| U6 | TCA9535PWR (GPIO expander) | 1 | 0,90 | 0,90 | |
| U9 | LM5163QDDARQ1 (buck 100 V, 0,5 A ; remplace le LM5164DDAR épuisé) | 1 | 2,20 | 2,20 | C2877984 |
| U4 + TR1 | Driver VPS8505 + transfo VPT85BB-01A | 1+1 | 1,8 + 5,0 | 6,80 | ⚠ transfo VPSC, listé chez JLCPCB/LCSC (C2875071) : vérifier stock et assemblage au devis |
| L1 | 100 µH YNR1050-101M (10×10) | 1 | 0,50 | 0,50 | C5174474 |
| D5, D9 | Diodes SMA 100 V | 2 | 0,04 | 0,08 | |
| J2, J4 | RJ45 blindées (RC02535) | 2 | 0,40 | 0,80 | TH |
| H15–H22 | Embases IDC 10P femelles | 8 | 0,20 | 1,60 | TH — réceptacles des sous-cartes |
| J11, J12 + divers | Borniers à vis + headers + jumpers | — | — | 1,50 | TH |
| — | MLCC, résistances, LED, 1N4148W, elco | ~60 | — | 1,70 | |
| **Total composants** | | | | **≈ 27 $** | dont ≈ 4 $ de TH |

### Coût par quantité

Hypothèses : setup + pochoir ≈ 25 $/commande, ~15 références « Extended »
× 3 $ ≈ 45 $, pose SMT ≈ 5 $/carte, TH principal soudé à la main (RJ45 +
IDC + borniers, ~45 min/carte) ou +4 $/carte en assemblage TH JLC.

| Qté | PCB (170×100) | Frais fixes asm. | Composants + pose | **Total** | **€/carte** |
|---|---|---|---|---|---|
| 5 | ≈ 18 $ | ≈ 70 $ | ≈ 165 $ | **≈ 253 $** | **≈ 47 €** |
| 10 | ≈ 28 $ | ≈ 70 $ | ≈ 330 $ | **≈ 428 $** | **≈ 40 €** |
| 30 | ≈ 65 $ | ≈ 70 $ | ≈ 990 $ | **≈ 1125 $** | **≈ 35 €** |

⚠ Points de vigilance carte mère :

- **INA237** : stock TI fluctuant — vérifier chez JLC au moment du devis,
  sinon INA238 (pin-compatible, plus précis) ou consigne LCSC.
- **VPT85BB-01A** (transfo d'isolation) : fabricant VPSC, listé chez
  JLCPCB/LCSC (C2875071) ; vérifier le stock et le mode d'assemblage au
  devis.
- BOM/CPL de la carte mère : complets (`hardware/BMU-v2-48v/jlcpcb/assembly/`).
  J1, J3 et les embases H15–H26 sont au BOM mais hors CPL (attribut
  « exclure des fichiers de placement ») : à souder à la main, ou à
  ajouter au CPL si l'on commande l'assemblage traversant.

## 3. Besoin en cartes par option système

| Option | Cartes mères | Sous-cartes | Run conseillé | Coût cartes estimé* |
|---|---|---|---|---|
| **A — 15 kWh / 10 kW** (≥ 8 voies fermées) | 4 | 16 | 5 mères + 20 sous | ≈ 253 + 130 $ ≈ **355 €** |
| **B — 4 kWh départ** (4 voies) | 1 | 4 | 5 mères + 5 sous (rab pour A) | ≈ 253 + 54 $ ≈ **285 €** |
| **C — tournée AliExpress** | 1 | 4 | idem B | idem B |

\* hors port + TVA ≈ +25 % ; le run de B couvre déjà les mères de A (5 ≥ 4) :
passer de B à A ne coûte que le run de sous-cartes supplémentaires (+12, ou +11 avec la réserve du run de 5).

La fabrication des cartes pèse **≈ 12 %** du budget système (≈ 355 € sur ≈ 2 940 €, option A) : l'essentiel
reste l'électronique de puissance Victron et les panneaux (voir
`comparatif-materiel.md` §6).

## 4. Dossier de devis JLCPCB (préparé, pas commandé)

Paramètres relevés dans les fichiers KiCad (branche `fix/schematic-audit`).
À saisir dans le devis en ligne ; le devis fait foi.

| Paramètre | Carte mère `BMU-v2-48v` | Sous-carte `BMU_switch_mosfet_48v` |
|---|---|---|
| Couches | **4** (F, In1, In2, B) | 2 |
| Dimensions | 170 × 100 mm | 38,0 × 85,5 mm |
| Épaisseur | 1,6 mm (empilage KiCad : 0,1 + 1,24 + 0,1 mm de diélectrique) | 1,6 mm |
| Cuivre | 35 µm (1 oz) partout | 35 µm (1 oz) |
| Piste minimale | 0,2 mm | 0,2 mm (puissance en zones) |
| Vias | 1 433 × Ø 0,8 / perçage 0,4 mm | 827 × Ø 0,6 / perçage 0,3 mm |
| Perçage minimal | 0,4 mm | 0,3 mm |
| Trous non métallisés | 12 (8 × Ø 2,7 ; 4 × Ø 3,4) | 4 × Ø 2,7 |
| Fentes fraisées | 2, largeur 1 mm (contours fermés) | — |
| Impédance contrôlée | non | non |
| Finition | non fixée dans KiCad : HASL sans plomb ou ENIG, à choisir | idem |
| Fichiers | `hardware/BMU-v2-48v/jlcpcb/gerber/` | `hardware/BMU_switch_mosfet_48v/jlcpcb/gerber/` |
| BOM / CPL | 37 lignes / 91 placements | 7 lignes / 21 placements |

Non établi : si l'empilage KiCad correspond à un empilage 4 couches
standard de JLCPCB. Sans impédance contrôlée, l'empilage standard suffit
a priori, mais il faut le vérifier au devis. Il faut aussi vérifier si
le cuivre de 1 oz suffit aux courants de voie (point ouvert de l'audit,
§ 2).

**Assemblage.**
- Les traversants restés au CPL seront posés par JLCPCB (assemblage
  THT) : J2/J4 (RJ45) et J11/J12 (borniers) sur la carte mère, U2/U3
  (embases IDC) sur la sous-carte.
- Les traversants suivants sont **soudés à la main** et ne figurent ni
  au BOM JLCPCB ni au CPL :

| Carte | Repères | Pièce | LCSC | Qté/carte |
|---|---|---|---|---|
| Mère | H15–H22 | Embase femelle 2×5 2,54 (FH-00020) | C2685204 | 8 |
| Mère | H23–H26 | Barrette 3 points 2,54 | C429954 | 4 |
| Mère | J1 | Barrette femelle 1×4 2,54 | C2718488 | 1 |
| Mère | J3 | Barrette 1×2 2,54 (« Manual ON ») | C27985187 | 1 |
| Sous-carte | U1 | Barrette 1×2 2,54 | C32713268 | 1 |

**Stocks à surveiller au devis** (LCSC, 3 décembre 2026) :
- RJ45 C708669 : 40, alors qu'il en faut 2 par carte mère ;
- R6 de la sous-carte C543001 : 20. Repli : C4261530, 200 mW, 407 en
  stock ;
- U9 LM5163QDDARQ1 C2877984 : 654 ;
- L1 C5174474 : 620. L'appui de L1 sur son empreinte reste à confirmer
  avant commande.

## Sources prix

- [LCSC — IRF5210STRLPBF C2622 (≈ 0,46 $)](https://lcsc.com/product-detail/MOSFETs_Infineon-Technologies-IRF5210STRLPBF_C2622.html)
- [JLCPCB — INA237AIDGSR C2864837](https://jlcpcb.com/partdetail/TexasInstruments-INA237AIDGSR/C2864837)
- Barème JLCPCB 2 couches économique + assemblage éco (setup/stencil/extended
  parts) — à re-chiffrer sur le devis en ligne au moment de la commande.
