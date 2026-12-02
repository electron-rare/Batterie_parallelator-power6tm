# power6tm — architecture énergie 48 V : onduleur, chargeurs (secteur + PV), branchement

**Date** : 2026-07-07 (corrigée le 2026-12-02 d'après l'[audit](../audit/2026-12-02-audit.md)) ·
**Statut** : proposition (choix matériel à valider à l'achat)
**Amont** : dépôt public
[KXKM_Batterie_Parallelator](https://github.com/KomplexKapharnaum/KXKM_Batterie_Parallelator)
(GPL-3) — variante 13s : carte mère `BMU-v2-48v` + sous-carte MOSFET 48 V,
fenêtre bus **39,0–54,6 V**. Le firmware est dans cet amont ; ce dépôt-ci
n'en contient pas.

## 1. Contexte et objectif

L'installation actuelle (packs 7s, classe 24 V) alimente le son via un
**convertisseur Cotek 700 W** (pur sinus, coupure basse 21 V ≈ 3,0 V/él.) et
se recharge via un boîtier électrique 230 V existant (PowerCon TRUE ONE →
inter. diff. 40 A/30 mA → C16 → contacteur KM1 en inverseur de source →
départs « PC Convertisseur » et « PowerCON Chargeur »).

**power6tm** est le pendant énergie de la variante 13s : un système complet

- onduleur **48 V → 230 V AC** (pur sinus) pour la sono ;
- recharge **double source** : secteur 230 V **ou** photovoltaïque (MPPT) ;
- schémas de branchement des cartes BMU 48 V entre packs et bus.

## 1bis. Dimensionnement cible (sound system)

**Cahier des charges** : bancs de **4 à 15 kWh**, **pics 10 kW sur le
230 V** (programme musical : continu estimé 2,5–4 kW, facteur de crête
sono ≈ 3–4).

Côté DC (η onduleur ≈ 93 %) :

| Grandeur | à 48 V nom. | à 39 V (fin de décharge) |
|---|---|---|
| Pic 10 kW | ≈ 225 A | **≈ 275 A** |
| Continu 3 kW | ≈ 67 A | ≈ 83 A |

Le banc en packs 13s génériques (BMS intégré) :

| Taille pack (exemples) | 4 kWh | 15 kWh |
|---|---|---|
| 13s4p ~0,5 kWh | 8 packs | 30 packs |
| 13s 20 Ah ~1 kWh | 4 packs | 15 packs |
| 13s 40 Ah ~1,9 kWh | 2 packs | 8 packs |

⚠ 30 packs de 0,5 kWh dépassent les 16 voies de l'option A : avec ce format,
15 kWh n'est pas atteignable sans regrouper des packs en parallèle avant la
BMU. Dès 1 kWh par pack (15 packs), 16 voies suffisent.

**Contrainte BMU** : une voie (sous-carte 8× IRF5210, ~30 mΩ par voie)
tient ≈ **15–20 A continus** et des pics courts 30–40 A (estimation, à
valider au banc : voir l'[audit](../audit/2026-12-02-audit.md)). Le courant
de pic se répartit sur les voies fermées :

- **Pics 10 kW → au minimum ≈ 8 voies fermées** (cas minimal : 275/8 ≈ 34 A
  par voie en crête, 83/8 ≈ 10 A en continu) — soit 2 cartes mères
  pleines. Avec les 16 voies de l'option A : ≈ 17 A par voie en crête,
  ≈ 5 A en continu.
- Banc 4 kWh en 2–4 packs : **limiter les pics à ≈ 4–5 kW** ou renforcer
  les sous-cartes (FETs plus gros / barre bus dédiée) — à traiter comme
  variante « haute puissance » de la sous-carte si besoin.

Câblage bus : **70 mm²** (ou 2× 35 mm²) sur le tronçon bus → onduleur,
fusible principal **classe T / NH 350 A** (la crête de 2× MultiPlus-II vaut
≈ 303 A à 39 V), barres bus cuivre ;
l'arrivée de chaque pack reste en 6 mm² / Anderson SB50 (≤ 40 A).

## 2. Choix onduleur 48 V → 230 V AC

⚠ Le cahier des charges **pics 10 kW** disqualifie les petits onduleurs
« continuité avec l'existant » (Cotek SK ≤ 1,5 kW) : ils restent listés pour une
config d'appoint, mais la classe visée est **4–5 kVA continu / ~10 kW
crête**, ce qui pointe vers les combinés (§2bis).

| Modèle | P cont. | Pic | Entrée DC | Remarques |
|---|---|---|---|---|
| Cotek SK-700-248 | 700 W | 1,4 kW | 42–60 V | Petite config d'appoint uniquement (continuité d'un SK 700 W 24 V existant) |
| Cotek SK-1500-248 | 1500 W | 3 kW | 42–60 V | Idem, moyenne config |
| Victron Phoenix 48/800 | 650 W | 1,5 kW | 36,8–62 V | Appoint, VE.Direct |
| Générique AliExpress 1000 W | ~800 W réels | — | 40–60 V | Secours/tournée seulement — voir sourcing |

## 2bis. Option combinée : onduleur + chargeur + transfert intégrés

Un **combiné onduleur/chargeur** (Victron MultiPlus, Studer Xtender) remplace
à lui seul l'onduleur, le chargeur secteur **et la fonction inverseur KM1 du
boîtier AC** (transfert interne type UPS ~20 ms) :

| Modèle | Onduleur cont. | Pic | Chargeur | Transfert AC | Remarques |
|---|---|---|---|---|---|
| **2× Victron MultiPlus-II 48/3000/35-32 en parallèle** ✅ | 4,8 kW | **≈ 11 kW** | 2× 35 A = 70 A | 2× 32 A | Couvre les vrais pics 10 kW + **redondance de tournée** (1 seul = mode dégradé 5,5 kW crête) ; VE.Bus parallèle natif |
| Victron MultiPlus-II 48/5000/70-50 | 4,0 kW | 9,0 kW | 70 A | 50 A | Mono-boîtier plus simple et moins cher — si les pics restent ≤ 9 kW |
| Victron Quattro 48/8000/110 | 6,4 kW | 16 kW | 110 A | 2× 100 A | Marge maximale, 2 entrées AC (groupe + secteur) — lourd et cher |
| Studer Xtender XTH 8000-48 | 7 kVA | 21 kVA (5 s) | 120 A | 50 A | Premium suisse, le meilleur en surcharge — budget ~2× Quattro |
| Victron MultiPlus 48/1200/13-16 | 1,0 kW | 2,4 kW | 13 A | 16 A | Petite config d'appoint (ancienne reco avant le CdC 10 kW) |
| Hybride AliExpress 6 kW « tout-en-un » | ~5 kW | ~10 kW | 60–100 A | oui | Intègre un MPPT ; qualité variable, réglage 54,6 V à vérifier absolument — voir sourcing |

**Recommandation : 2× MultiPlus-II 48/3000/35-32 en parallèle VE.Bus.**
Seule option qui tient les pics 10 kW **et** apporte la redondance
(spectacle : un boîtier HS = show à mi-puissance, pas de noir). Chargeur
cumulé 70 A (≈ 3,8 kW) : un banc 15 kWh se recharge en ≈ 4,5 h secteur.
Basculement secteur/batterie sans coupure (KM1 → bypass manuel), profil Li
custom **54,6 V absorption / 54,0 V float**, supervision VE.Bus — même
écosystème que le MPPT VE.Direct (passerelle VE.Direct → InfluxDB
existante). Coupure basse programmée ≈ **40,3 V** (3,1 V/él.), 2ᵉ étage de
protection derrière BMS et BMU (pour mémoire, l'installation 7s actuelle
coupe à 21 V, soit 3,0 V/él.).

Variante mono-boîtier : MultiPlus-II 48/5000/70-50 si le 10 kW est un
chiffre rond plutôt qu'une mesure (9 kW de crête réelle).

Dimensionnement DC (pics 10 kW) : **≈ 275 A à 39 V** → tronçon bus →
onduleurs en **70 mm²** (ou 2× 35 mm²), **fusible classe T/NH 350 A**
(crête 2× MultiPlus-II ≈ 303 A à 39 V : un 300 A serait sous la crête),
barres bus cuivre, sectionneur 400 A. ⚠ Entrée très capacitive (2 boîtiers) :
**précharge obligatoire**, par une **résistance externe 100 Ω/25 W**
shuntée par le sectionneur. Les cartes BMU ne portent pas de précharge.

## 3. Recharge — source A : secteur 230 V → 54,6 V (13s)

**Avec les MultiPlus-II, la charge secteur est intégrée** (70 A cumulés ≈
3,8 kW → 15 kWh en ≈ 4,5 h, 4 kWh en ≈ 1,2 h). Un chargeur séparé ne sert
que pour la petite config sans combiné ou comme appoint d'atelier :

| Modèle | P | I à 54,6 V | Usage |
|---|---|---|---|
| Chargeur MultiPlus-II (intégré) ✅ | 3,8 kW | 70 A | Charge principale du banc |
| Mean Well NPB-750-48 (plage de charge automatique) | 750 W | ≈ 11,3 A | Petite config / atelier |
| NPB-1200-48 | 1200 W | ≈ 18 A | Idem, plus rapide |
| Générique AliExpress 54,6 V/10 A | 600 W | 10 A | 2× moins cher que NPB, CV fixe usine — voir sourcing |

La répartition entre packs se fait par la BMU (voies fermées = packs en
parallèle) ; les BMS de chaque pack limitent individuellement. À 70 A sur un
banc de 8 packs : ≈ 9 A/pack — vérifier la limite de charge du BMS de chaque
modèle de pack (souvent 5–10 A) et **réduire le courant chargeur en
conséquence** (réglable par DIP/VictronConnect).

## 4. Recharge — source B : photovoltaïque (MPPT type Victron)

Un chargeur solaire MPPT sur le **même bus 48 V**, en parallèle du chargeur
secteur (les deux sont des sources CC/CV limitées en courant : pas de
diode-OR nécessaire ; le MPPT exige la batterie présente pour démarrer).

Dimensionnement : recharger 15 kWh sur une journée solaire utile (~4–5 h
équivalent plein soleil) demande **3,5–4,7 kWc** de panneaux ; un banc
4 kWh se contente de ~1,3 kWc. Avec 2,55 kWc, la production est de
**≈ 8–11 kWh/j**, soit environ 2/3 du banc par jour.

| Contrôleur | PV max | I charge | P charge à 54,6 V | Remarques |
|---|---|---|---|---|
| **Victron SmartSolar 150/70** ✅ | 150 V | 70 A | 3,8 kW | 2 strings de 3 × 425 W (2,55 kWc) en parallèle (Voc froid ≈ 128 V < 150 V ✓) ; profil Li **custom : absorption 54,6 V, float 54,0 V ou off** via VictronConnect BT |
| Victron SmartSolar 150/35 | 150 V | 35 A | 1,9 kW | Config 4 kWh / 1 string 3 × 425 W (Voc froid ≈ 128 V < 150 V ✓) — extensible en ajoutant un 2ᵉ contrôleur |
| Victron SmartSolar 250/100 | 250 V | 100 A | 5,5 kW | Champ > 4 kWc, strings plus longs — au-delà du besoin |
| Générique MPPT 48 V « Li » AliExpress | 100–150 V | 20–40 A | ≤ 2 kW | Vérifier que la tension d'absorption est réglable **précisément à 54,6 V** (beaucoup ne proposent que 58,4 V LiFePO4 16s !) |

**Recommandation : SmartSolar 150/70** + **2 strings de 3 × 425 W**
(2,55 kWc, Vmp ≈ 105 V) pour la config 15 kWh — recharge solaire
≈ 8–11 kWh/j (environ 2/3 du banc par jour) ; un champ de ≈ 4 kWc
rechargerait le banc en une journée. Pour démarrer (4 kWh), un **150/35 + 1 string** suffit et le
2ᵉ string/contrôleur s'ajoute plus tard. Les MPPT sont modulaires : on peut
paralléliser plusieurs contrôleurs sur le même bus. Télémétrie VE.Direct →
réutiliser la passerelle VE.Direct → InfluxDB existante.

⚠ **Réglage impératif du profil Li** : absorption **54,6 V**, float ≤ 54,0 V
(ou désactivé), pas d'égalisation, coupure température basse activée.
Le préréglage « Li-ion » Victron d'usine du SmartSolar vise du LiFePO4 16s (56,8 V) —
**ne pas l'utiliser tel quel sur du 13s NMC.**

⚠ Point de validation banc (risque n°1 hérité de la note 48 V) :
comportement des BMS de packs en **charge parallèle** — vérifier qu'aucun BMS
ne coupe sur back-feed quand un pack plus chargé débite dans un pack plus
vide à la fermeture de voie.

## 5. Schémas de branchement

Deux schémas dans `docs/branchement/` :

1. **`branchement-48v-systeme.svg`** — côté DC : packs 13s → sous-cartes
   MOSFET 48 V enfichées sur les cartes mères BMU-v2-48v (4 voies, mesure
   INA237 + commutation back-to-back, ≥ 2 cartes pour les pics 10 kW) →
   bus 48 V commun (barres cuivre) → sectionneur + fusible classe T 350 A
   + précharge → onduleurs 2× MultiPlus-II 48/3000 → 230 V AC. Le MPPT PV
   injecte sur le même bus. Chaînage RJ45 entre cartes (J2/J4 en
   parallèle côté chaîne, ISO1540 + VPS8505 vers la logique locale), tête de bus
   I2C_repeater + ESP32.
2. **`branchement-ac-boitier.svg`** — côté AC : reprise du boîtier existant :
   PowerCon TRUE ONE entrée 230 V → inter. diff.
   40 A/30 mA type AC → disjoncteur C16 → **KM1 en inverseur de source**
   (secteur présent : sortie AC sur secteur + chargeur alimenté ; secteur
   absent : contacts NF basculent la sortie AC sur l'onduleur). Aucune
   modification du boîtier : seuls les équipements branchés changent.
   **Option MultiPlus** : AC-in pris directement après le C16, AC-out vers
   la sortie 230 V — le transfert est interne, KM1 reste en bypass manuel.
   ⚠ À pleine charge 70 A DC l'AC-in tire ≈ 17–18 A (rendement < 100 %)
   + les charges traversantes : **limiter l'AC-in à 16 A via
   VictronConnect** (≈ 64 A DC de charge au maximum ; PowerAssist complète
   sur batterie) ou passer le départ en C20.

## 6. Reste à faire

- [ ] Valider prix/dispo (voir `docs/sourcing/comparatif-materiel.md`).
- [ ] Préciser le pack 13s retenu (capacité, courant BMS charge/décharge) →
  fige le nombre de voies et le partage de courant.
- [ ] Étudier la variante « haute puissance » de la sous-carte MOSFET si
  pics 10 kW avec < 8 voies (FETs plus gros, barre bus, thermique).
- [ ] Banc : essai charge parallèle 2 packs 13s (back-feed BMS).
- [ ] Banc : profil Li custom 54,6 V sur SmartSolar réel + log VE.Direct.
- [ ] Banc : configuration parallèle VE.Bus des 2 MultiPlus-II + mesure
  inrush à l'oscillo → précharge définitive.
- [ ] Choisir le format panneau (3s ~425 W rigide vs pliable tournée).
- [ ] Supervision : Cerbo GX (VE.Bus + 2× VE.Direct) vs passerelle
  passerelle VE.Direct → InfluxDB existante — trancher.
