# power6tm — architecture énergie 48 V : onduleur, chargeurs (secteur + PV), branchement

**Date** : 2026-07-07 · **Statut** : proposition (choix matériel à valider à l'achat)
**Amont** : repo `KXKM_Batterie_Parallelator` — variante 13s
(`docs/superpowers/specs/2026-07-05-bmu-48v-13s-variant-design.md`,
carte mère `BMU-v2-48v` + sous-carte MOSFET 48 V, fenêtre bus **39,0–54,6 V**)

## 1. Contexte et objectif

Le parc actuel (packs 7s, 24 V classe) alimente le son via un **convertisseur
Cotek 700 W** (pur sinus, coupure basse 21 V ≈ 3,0 V/él.) et se recharge via
le boîtier électrique 230 V existant (PowerCon TRUE ONE → inter. diff.
40 A/30 mA → C16 → contacteur KM1 en inverseur de source → départs
« PC Convertisseur » et « PowerCON Chargeur », cf. `boitier elec.qet`,
dossier `NRJ Chargeur-cotek`).

**power6tm** est le pendant énergie de la variante 13s : un système complet

- onduleur **48 V → 230 V AC** (pur sinus) pour la sono ;
- recharge **double source** : secteur 230 V **ou** photovoltaïque (MPPT) ;
- schémas de branchement des cartes BMU 48 V entre packs et bus.

## 2. Choix onduleur 48 V → 230 V AC

| Modèle | P cont. | Entrée DC | Coupure basse | Remarques |
|---|---|---|---|---|
| **Cotek SK-700-248** ✅ | 700 W | 40–62 V | ≈ 40 V (3,08 V/él.) | Continuité directe du SK 700 W 24 V du parc : même gabarit, mêmes protections, charge son existante déjà dimensionnée 700 W |
| Cotek SK-1500-248 | 1500 W | 40–62 V | ≈ 40 V | Option grosse sono ; double le courant bus (≈ 35 A à 48 V) → câblage 16 mm², fusible 63 A |
| Victron Phoenix 48/800 | 650 W | 38–66 V | prog. (VictronConnect) | Alternative sérieuse : VE.Direct (télémétrie déjà utilisée au parc), coupure basse programmable au volt près |
| Générique AliExpress 1000 W | ~800 W réels | 40–60 V | ≈ 40 V | 3–5× moins cher ; qualité sinus/THD et tenue thermique à vérifier — voir sourcing |

## 2bis. Option combinée : onduleur + chargeur + transfert intégrés

Un **combiné onduleur/chargeur** (Victron MultiPlus, Studer Xtender) remplace
à lui seul l'onduleur, le chargeur secteur **et la fonction inverseur KM1 du
boîtier AC** (transfert interne type UPS ~20 ms) :

| Modèle | Onduleur | Chargeur | Transfert AC | Remarques |
|---|---|---|---|---|
| **Victron MultiPlus 48/1200/13-16** ✅ | 1200 VA | 13 A (ajust. → 54,6 V) | 16 A | VE.Bus, PowerAssist, profil Li custom via VictronConnect/MK3 |
| Victron MultiPlus 48/800/9-16 | 800 VA | 9 A | 16 A | Version compacte, suffit pour la charge son actuelle (700 W) |
| Studer Xtender XTS 1400-48 | ~1100 VA | ~12 A | 16 A | Premium suisse, Smart-Boost, très robuste — nettement plus cher |
| Hybride AliExpress 3 kW « tout-en-un » | ~2400 W | 20–60 A | oui | Intègre aussi un MPPT PV ; qualité variable, réglage 54,6 V à vérifier absolument — voir sourcing |

**Recommandation générale : MultiPlus 48/1200/13-16.** À prix quasi égal à la
paire Cotek + Mean Well (~550 € vs ~620 €), il ajoute le basculement
secteur/batterie sans coupure (KM1 devient superflu ou simple bypass manuel),
le chargeur adaptatif réglé **54,6 V absorption / 54,0 V float** et la
supervision VE.Bus — qui s'intègre au même écosystème que le MPPT VE.Direct
déjà prévu (passerelle `kxkm_Ve.direct`/InfluxDB du parc).

L'option « à la carte » Cotek SK-700-248 + NPB-750-48 reste valable pour la
**continuité du parc** (mêmes gabarits, boîtier KM1 existant inchangé) :

La coupure basse ≈ 40 V du SK-700-248 tombe à
3,08 V/élément sur 13s — cohérente avec la politique du parc (21 V sur 7s =
3,0 V/él.) : l'onduleur fait 2ᵉ étage de protection décharge derrière le BMS
des packs et la BMU. (Sur MultiPlus/Xtender, ce seuil est **programmable** —
régler la coupure onduleur à ≈ 40,3 V soit 3,1 V/él.)

Dimensionnement DC (700 W, η ≈ 90 %) : **I bus ≈ 20 A à 39 V** → câble
6 mm², **fusible Midi/MEGA 32 A** au départ bus, sectionneur bipolaire.
⚠ Entrée capacitive : prévoir la **précharge** (résistance 100 Ω/25 W
shuntée par le sectionneur, ou enclenchement première voie BMU avec
résistance de précharge — cf. note 48 V, §risques).

## 3. Recharge — source A : secteur 230 V → 54,6 V (13s)

Série **Mean Well NPB** : sortie ajustable **42–80 V** (modèles -48), courbe
CC → CV compatible Li-ion, remote ON/OFF — à monter derrière le départ
« PowerCON Chargeur » du boîtier AC.

| Modèle | P | I à 54,6 V | Usage |
|---|---|---|---|
| NPB-450-48 | 450 W | ≈ 6,8 A | 1–2 packs, sans ventilateur |
| **NPB-750-48** ✅ | 750 W | ≈ 10 A | Banc 4 packs : ≈ 2,5 A/pack, équivalent au chargeur d'origine d'un pack ×4 |
| NPB-1200-48 | 1200 W | ≈ 17 A | Banc 8 packs ou charge rapide |
| Générique AliExpress 54,6 V/10 A | 600 W | 10 A | 2× moins cher, CV fixe 54,6 V usine — voir sourcing |

**Recommandation : NPB-750-48 réglé 54,6 V / 10 A** (ou le générique 10 A
AliExpress en second boîtier de tournée). La répartition entre packs se fait
par la BMU (voies fermées = packs en parallèle) ; les BMS de chaque pack limitent
individuellement.

## 4. Recharge — source B : photovoltaïque (MPPT type Victron)

Un chargeur solaire MPPT sur le **même bus 48 V**, en parallèle du chargeur
secteur (les deux sont des sources CC/CV limitées en courant : pas de
diode-OR nécessaire ; le MPPT exige la batterie présente pour démarrer).

| Contrôleur | PV max | I charge | Batterie 48 V | Remarques |
|---|---|---|---|---|
| **Victron SmartSolar 150/35** ✅ | 150 V | 35 A | oui | 3 panneaux ~425 W en série (Voc froid < 150 V) ; profil Li **custom : absorption 54,6 V, float 54,0 V ou off** via VictronConnect BT |
| Victron SmartSolar 100/20-48 | 100 V | 20 A | oui | Limite : à 48 V il faut Vpv > Vbat+5 V → 2 panneaux série Voc ≈ 88–96 V, marge froide quasi nulle sur 100 V — déconseillé sauf panneaux 60 cellules |
| Générique MPPT 48 V « Li » AliExpress | 100–150 V | 20–40 A | oui | Vérifier que la tension d'absorption est réglable **précisément à 54,6 V** (beaucoup ne proposent que 58,4 V LiFePO4 16s !) |

**Recommandation : SmartSolar 150/35** + **3 panneaux ≈ 425 W en série**
(string ~1275 Wc, Voc froid ≈ 3 × 45 V ≈ 135 V < 150 V ✓, Vmp ≈ 105 V).
Charge max 35 A — au-delà du NPB : c'est la source de charge la plus rapide
du système. Télémétrie VE.Direct → réutiliser la passerelle
`kxkm_Ve.direct` / VE.Direct2InfluxDB existante du parc.

⚠ **Réglage impératif du profil Li** : absorption **54,6 V**, float ≤ 54,0 V
(ou désactivé), pas d'égalisation, coupure température basse activée.
Le préréglage « Li-ion » Victron d'usine vise du LiFePO4 16s (57,6 V) —
**ne pas l'utiliser tel quel sur du 13s NMC.**

⚠ Point de validation banc (risque n°1 hérité de la note 48 V) :
comportement des BMS de packs en **charge parallèle** — vérifier qu'aucun BMS
ne coupe sur back-feed quand un pack plus chargé débite dans un pack plus
vide à la fermeture de voie.

## 5. Schémas de branchement

Deux schémas dans `docs/branchement/` :

1. **`branchement-48v-systeme.svg`** — côté DC : 4 packs 13s → sous-cartes
   MOSFET 48 V enfichées sur la carte mère BMU-v2-48v (4 voies, mesure
   INA237 + commutation back-to-back) → bus 48 V commun → sectionneur +
   fusible 32 A + précharge → onduleur → 230 V AC. Les deux chargeurs
   (NPB secteur + MPPT PV) injectent sur le même bus. Chaînage RJ45 isolé
   (ISO1540 + VPS8505) vers les cartes suivantes, tête de bus I2C_repeater
   + ESP32.
2. **`branchement-ac-boitier.svg`** — côté AC : reprise du boîtier existant
   (`boitier elec.qet`) : PowerCon TRUE ONE entrée 230 V → inter. diff.
   40 A/30 mA type AC → disjoncteur C16 → **KM1 en inverseur de source**
   (secteur présent : sortie AC sur secteur + chargeur alimenté ; secteur
   absent : contacts NF basculent la sortie AC sur l'onduleur). Aucune
   modification du boîtier : seuls les équipements branchés changent.
   **Option MultiPlus** : AC-in pris directement après le C16, AC-out vers
   la sortie 230 V — le transfert est interne, KM1 reste en bypass manuel.

## 6. Reste à faire

- [ ] Valider prix/dispo (voir `docs/sourcing/comparatif-materiel.md`).
- [ ] Banc : essai charge parallèle 2 packs 13s (back-feed BMS).
- [ ] Banc : profil Li custom 54,6 V sur SmartSolar réel + log VE.Direct.
- [ ] Mesure inrush onduleur à l'oscillo → précharge définitive.
- [ ] Choisir le format panneau (3s ~425 W rigide vs pliable tournée).
- [ ] Si pilotage charge : NPB-750-48-CAN + transceiver CAN (hors scope).
