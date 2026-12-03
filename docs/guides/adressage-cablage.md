# Guide d'adressage (ponts de soudure) et de câblage des cartes BMU

> ⚠ **Projet en développement — ne pas fabriquer.** Ce guide décrit le
> schéma KiCad, aligné sur le PCB de production (décembre 2026) ; voir
> l'[audit](../audit/2026-12-02-audit.md) pour les points ouverts.

**Cartes concernées** : BMU v2 (24 V) et BMU-v2-48v — l'adressage et la
connectique sont identiques. Connectivité extraite de la netlist KiCad
(`hardware/BMU-v2-48v/`). Plan des ponts : `plan-ponts-soudure.svg`
(vue de dessous — **tous les ponts sont côté cuivre arrière**).

## 1. Principe

Jusqu'à **4 cartes mères** partagent le même bus I2C (chaîné en RJ45). Chaque carte porte **4 voies** (1 INA237 + 1 sous-carte
MOSFET par voie) et **1 TCA9535** (commande des FETs + LEDs). Toutes les
adresses doivent être uniques sur le bus :

| Carte | TCA9535 | INA237 (voies 1→4) |
|---|---|---|
| 1 | 0x20 | 0x40 · 0x41 · 0x42 · 0x43 |
| 2 | 0x21 | 0x44 · 0x45 · 0x46 · 0x47 |
| 3 | 0x22 | 0x48 · 0x49 · 0x4A · 0x4B |
| 4 | 0x23 | 0x4C · 0x4D · 0x4E · 0x4F |

Le firmware valide la topologie au boot : `Nb_TCA × 4 == Nb_INA`
(sinon fail-safe : toutes les voies restent ouvertes).

## 2. Adressage INA237 — règle générale

L'adresse INA237 = `0x40 + 4×val(A1) + val(A0)`, où chaque broche
d'adresse est raccordée à l'un des 4 nets :

| Raccordement | Valeur |
|---|---|
| GND | 0 |
| +3,3 V | 1 |
| SDA | 2 |
| SCL | 3 |

Sur la carte : **A1 code le numéro de carte, A0 code le numéro de voie.**
Chaque broche d'adresse dispose de **2 ponts à 3 pastilles** (pastilles
numérotées sur la sérigraphie, la centrale « 2 » = broche d'adresse) :

- pont « bus » : `1 = SDA · 2 = broche · 3 = SCL`
- pont « alim » : `1 = +3,3 V · 2 = broche · 3 = GND`

| Voie | A0 bus | A0 alim | A1 bus | A1 alim |
|---|---|---|---|---|
| 1 | JP2 | JP4 | JP3 | JP5 |
| 2 | JP6 | JP8 | JP7 | JP9 |
| 3 | JP10 | JP12 | JP11 | JP13 |
| 4 | JP17 | JP19 | JP18 | JP20 |

> ⚠ **Règle d'or : exactement UN pont par broche d'adresse** (sur l'un
> OU l'autre des deux jumpers de la paire, jamais les deux). Deux ponts
> simultanés court-circuitent par ex. SDA sur +3,3 V → bus I2C mort.
> Vérifier à l'ohmmètre avant la première mise sous tension.

## 3. Tableaux de soudure par carte

**A0 — identique sur les 4 cartes** (code la voie) :

| Voie | Net A0 | Pont à souder |
|---|---|---|
| 1 | GND | **JP4 : 2–3** |
| 2 | +3,3 V | **JP8 : 1–2** |
| 3 | SDA | **JP10 : 1–2** |
| 4 | SCL | **JP17 : 2–3** |

**A1 — dépend du numéro de carte** (même pont sur les 4 voies) :

| Carte | Net A1 | Ponts à souder (voies 1/2/3/4) |
|---|---|---|
| 1 | GND | **JP5, JP9, JP13, JP20 : 2–3** |
| 2 | +3,3 V | **JP5, JP9, JP13, JP20 : 1–2** |
| 3 | SDA | **JP3, JP7, JP11, JP18 : 1–2** |
| 4 | SCL | **JP3, JP7, JP11, JP18 : 2–3** |

(Carte 1 et 2 : aucun pont sur JP3/7/11/18 ; carte 3 et 4 : aucun pont
sur JP5/9/13/20.)

**TCA9535** — `0x20 + A2·4 + A1·2 + A0`, ponts `1 = +3,3 V · 3 = GND` :

| Carte | JP14 (A0) | JP15 (A1) | JP16 (A2) |
|---|---|---|---|
| 1 (0x20) | 2–3 | 2–3 | 2–3 |
| 2 (0x21) | **1–2** | 2–3 | 2–3 |
| 3 (0x22) | 2–3 | **1–2** | 2–3 |
| 4 (0x23) | **1–2** | **1–2** | 2–3 |

## 4. Vérification au premier boot

1. Ohmmètre : aucune continuité SDA↔SCL, SDA↔3,3 V, SDA↔GND (idem SCL).
2. Alimenter la carte seule (sans packs) et lire le scan I2C au boot
   (console série) : le firmware liste les INA et TCA détectés —
   comparer aux adresses attendues du §1.
3. Si une adresse manque : pont froid ou absent ; si une adresse
   inattendue apparaît : pont sur la mauvaise position.

## 5. Câblage d'une carte

Chemin de puissance d'une voie : `pack + → H5..H8 → shunt 2 mΩ →
IDC H15..H18 → sous-carte MOSFET (8 FET back-to-back) → IDC H19..H22 →
bus +BATT → bornier J11`.

| Point | Repère | Rôle |
|---|---|---|
| Entrée pack + | **H5 / H6 / H7 / H8** (voies 1–4) | arrivée du + de chaque pack |
| Entrée pack − | **H1 / H2 / H3 / H4** | retour − de chaque pack (GND commun) |
| Bus + | **J11** (bornier) | départ vers barre bus + (onduleur/chargeurs) |
| Bus − | **J12** (bornier) | départ vers barre bus − |
| **J3 — « Manual ON »** | **J3** | cavalier de forçage, **pas une alimentation** (voir l'avertissement ci-dessous) |
| Sous-carte MOSFET | **H15+H19** (v1), **H16+H20** (v2), **H17+H21** (v3), **H18+H22** (v4) | 2 embases IDC 10 pts par voie (courant réparti sur 10 broches) |
| Commande sous-carte | **H23 / H24 / H25 / H26** | header 3 pts : +3,3 V · CMD · GND — voir « Sous-carte » ci-dessous |
| RJ45 **J2** / **J4** | chaîne | deux RJ45 câblés en parallèle (mêmes broches) : l'un vers la tête de bus ou la carte précédente, l'autre vers la carte suivante |
| Barrette **J1** (4 pts) | bus local | +3,3 V · SCL · SDA · GND, côté logique locale (après l'ISO1540) : accès de mise au point |

Brochage RJ45 (J2 = J4) : 1, 2 = GND1 · 3 = SCL1 · 4 = SDA1 · 5 à 8 =
VCC (alimentation de la chaîne) · blindage 13, 14 = GND1. LED de J2 :
verte par R2 (220 Ω) sur VCC, jaune par R3 (220 Ω) sur +3,3 V. Il n'y a
pas de tampon I2C (TCA9517) sur la carte : les deux RJ45 sont un même
segment de bus.

> ⛔ **J3 = « Manual ON » : hors procédure de mise en service.** J3 amène
> la tension du pack 1 au buck U9 (LM5163, ex-LM5164), puis le signal
> `/MANUAL_SW` vers un OU à diodes sur la commande des 4 voies. J3 fermé : **les 4 voies se ferment et le
> firmware ne peut plus en ouvrir aucune**, même sur surintensité. Ne jamais
> le fermer en service. J3.1 est relié à l'**entrée du pack 1** (net
> `PACK1_IN`, broche 1 de H5), pas au bus +BATT : J3 alimente donc le buck
> depuis le pack 1.

**Sous-carte.** Le détrompage vient des deux embases IDC 10 points
(H15–H22) de chaque voie. H23–H26 (3 points : +3,3 V, CMD, GND) servent
une option, par exemple une commande de relais à la place des MOSFET ;
la sous-carte MOSFET n'utilise que deux de ces points.

**Fixation de la sous-carte.** Utiliser des **vis nylon** : les pastilles de
drain de Q5 et Q7 sont à 0,13 et 0,15 mm des trous de fixation ; une vis
métallique toucherait `/Drain` (au potentiel de la batterie voie fermée).

**Alimentation de la logique.** Elle vient de la tête de bus : le net VCC
arrive par les broches 5 à 8 des RJ45 J2/J4. Il alimente le côté chaîne
(ISO1540 côté 1) et, par le convertisseur isolé
VPS8505 + TR1 puis D5/D9, le rail local « +3,3 V » (INA237, TCA9535). Ce
rail n'est pas régulé : sa tension réelle n'est pas établie (voir
l'[audit](../audit/2026-12-02-audit.md)).

**Isolation et masse.** J2 et J4 sont du côté « chaîne » (masse GND1) ;
l'ISO1540 sépare la chaîne de la logique locale de la carte, où se
trouve J1. La masse de
la carte est le **bus −** (retour commun des packs), pas le potentiel de
son pack.

**Précharge.** La carte n'en porte pas : la précharge est **externe**
(résistance 100 Ω/25 W shuntée par le sectionneur, voir
[l'architecture](../specs/2026-07-07-power6tm-architecture.md)).

Chaînage système : `tête de bus → J2(carte 1) ; J4(carte 1) → J2(carte 2) ;
J4(carte 2) → J2(carte 3) ; J4(carte 3) → J2(carte 4)`. J2 et J4 étant en
parallèle, le sens est indifférent. Câbles RJ45 droits blindés.

Ordre de mise en service : 1) ponts + vérif ohmmètre, 2) sous-cartes
enfichées (vis nylon), 3) RJ45 chaînés, 4) alimentation de la
logique par la tête de bus (packs débranchés) + scan I2C, 5) raccordement des packs un par un, voies
ouvertes, 6) fermeture des voies par le firmware, avec la précharge
externe si un onduleur est raccordé.

## 5bis. Tête de bus — ESP32-S3-BOX-3

La tête de bus moderne est une **ESP32-S3-BOX-3** (firmware `firmware-idf` :
écran LVGL, BLE, MQTT/InfluxDB, OTA) posée sur son dock :

| Signal | Broche Box-3 | Vers |
|---|---|---|
| I2C SDA (bus principal, 100 kHz) | **GPIO 41** (dock) | carte I2C_repeater → RJ45 → **J2 ou J4 carte 1** |
| I2C SCL | **GPIO 40** (dock) | idem |
| GND | dock | commun avec la tête de chaîne |
| Alim Box | USB-C 5 V | alim USB dédiée (aucun connecteur 5 V sur la carte) |
| SD (persistance hors-ligne) | PMOD2 : CS 10, MOSI 11, CLK 12, MISO 13 | carte SD (logs InfluxDB offline) |
| I2C bus 2 (optionnel, bit-bang) | GPIO 38/39 (Kconfig `BMU_I2C_BB_*`) | bus auxiliaire |

Le scan I2C du §4 se lit sur la console série de la Box (`idf.py monitor`)
ou sur son écran (page système). Le firmware n'est **pas dans ce dépôt** : il vient de l'amont
[KXKM_Batterie_Parallelator](https://github.com/KomplexKapharnaum/KXKM_Batterie_Parallelator).
Firmware **48 V** :
`idf.py -DSDKCONFIG_DEFAULTS="sdkconfig.defaults;sdkconfig.defaults.48v" build flash`
— sur une Box déjà utilisée en 24 V, **effacer la NVS** (seuils persistés).
L'ancienne tête ESP32 (firmware PlatformIO v2) se câble au même point du
bus ; côté 48 V, builder l'env `kxkm-s3-16MB-48v`.

## 6. Références croisées

- Plan des ponts (vue de dessous) : [`plan-ponts-soudure.svg`](plan-ponts-soudure.svg)
- Schémas système : [`../branchement/`](../branchement/)
- Designs KiCad : [`../../hardware/`](../../hardware/)
- Firmware : classe de tension 24/48 V (`BMU_PACK_CLASS` ESP-IDF,
  `-DBATTERY_PACK_CLASS_48V` PlatformIO) — dans le dépôt amont
  [KXKM_Batterie_Parallelator](https://github.com/KomplexKapharnaum/KXKM_Batterie_Parallelator).
- Audit : [`../audit/2026-12-02-audit.md`](../audit/2026-12-02-audit.md)
