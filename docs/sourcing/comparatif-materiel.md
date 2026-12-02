# power6tm — comparatif matériel et prix (EU vs AliExpress)

**Date** : 2026-07-07 · Prix **indicatifs TTC**, relevés/estimés au 2026-07 —
à re-valider au moment de l'achat (fluctuations + frais de port + douane).
Prix MultiPlus-II revalidés fin 2026 (≈ 560–640 € TTC l'unité).
Politique : le matériel « sécurité » (protection AC, chargeur laissé sans
surveillance) en marque EU ; le matériel « performance » peut être doublé
d'un équivalent AliExpress de tournée.

## 1. Onduleur 48 V → 230 V AC (pur sinus)

| Produit | Source | Prix indicatif | Avis |
|---|---|---|---|
| **Cotek SK-700-248** | Cotek France / lerobuste.fr | ≈ 380–450 € | Option d'appoint (petite config) — continuité d'un SK 700 W 24 V existant ; la référence reste 2× MultiPlus-II |
| Cotek SK-1500-248 | ecodirect / Cotek France | ≈ 550–700 € | Option 1500 W |
| Victron Phoenix 48/800 | revendeurs Victron FR | ≈ 200–260 € | Bon plan sérieux : VE.Direct + coupure basse programmable |
| Phoenix 48/1200 | idem | ≈ 330–400 € | Palier intermédiaire 1000 W |
| Générique « pur sinus 1000 W 48 V » | AliExpress | ≈ 70–130 € | ⚠ Puissance annoncée optimiste (viser 2× la charge réelle), THD non spécifié, pas de certif — acceptable en secours/tournée, pas en principal |

## 1bis. Combinés onduleur + chargeur (+ transfert AC intégré)

| Produit | Source | Prix indicatif | Avis |
|---|---|---|---|
| **2× Victron MultiPlus-II 48/3000/35-32 (parallèle VE.Bus)** | APB Energy / batterie-solaire.com | ≈ 1120–1280 € (les 2) | **Recommandé** : 4,8 kW cont / ≈ 11 kW crête, chargeur cumulé 70 A, redondance de tournée |
| Victron MultiPlus-II 48/5000/70-50 | APB Energy / innpo.fr | ≈ 1250–1550 € | Mono-boîtier : 4 kW cont / 9 kW crête, chargeur 70 A — si pics ≤ 9 kW |
| Victron Quattro 48/8000/110 | APB Energy | ≈ 2500–3100 € | 6,4 kW cont / 16 kW crête, 2 entrées AC (groupe + secteur) |
| Studer Xtender XTH 8000-48 | EnerMoov / SINES | ≈ 4000–5000 € | 7 kVA cont / 21 kVA 5 s — le roi de la surcharge, budget × 2 |
| Victron MultiPlus 48/1200/13-16 | innpo.fr / batterie-solaire.com | ≈ 520–620 € | Petite config d'appoint (≤ 2,4 kW crête) |
| Studer Xtender XTS 1400-48 | ERM Energies / SINES | ≈ 1400–1700 € | Premium suisse, Smart-Boost — hors budget sauf exigence fiabilité extrême |
| Hybride « tout-en-un » 6 kW 48 V (onduleur+chargeur+MPPT) | AliExpress (PowMr et clones) | ≈ 450–700 € | ~5 kW cont / ~10 kW crête annoncés (optimiste) ; ⚠ vérifier réglage absorption 54,6 V au 0,1 V, ventilation bruyante, THD/qualité variable — option budget tournée uniquement, prévoir 2× la marge |

## 2. Chargeur secteur 230 V → 54,6 V (13s)

| Produit | Source | Prix indicatif | Avis |
|---|---|---|---|
| **Mean Well NPB-750-48** | TME / Farnell / RS | ≈ 180–220 € | Option d'appoint (atelier, petite config) — plage de charge automatique, courbe CC/CV Li, remote ON/OFF, ≈ 11,3 A ; la charge principale est celle des MultiPlus-II |
| Mean Well NPB-450-48 | idem | ≈ 130–160 € | Version silencieuse 6,8 A |
| Mean Well NPB-1200-48 | idem | ≈ 240–290 € | ≈ 18 A pour banc 8 packs |
| Chargeur 13S 54,6 V **10 A** (600 W) | AliExpress (~114 US$) | ≈ 100–115 € | Moitié prix du NPB — CV fixe usine 54,6 V ✓, ventilé bruyant, connecteurs à changer (souvent XT60/DC5525) |
| Chargeur 13S 54,6 V 5 A (OLED, ventilé) | AliExpress (~55 US$) | ≈ 50–60 € | Bon compromis pack individuel |
| Chargeur 13S 54,6 V 2 A | AliExpress | ≈ 20–30 € | Équivalent au chargeur d'origine constructeur, lent (~4 h/pack) |

⚠ Génériques AliExpress : vérifier à réception la **tension à vide réelle**
(multimètre : 54,6 V ± 0,1) et la coupure de fin de charge ; pas de charge
sans surveillance les premières sessions.

## 3. Chargeur PV (MPPT)

| Produit | Source | Prix indicatif | Avis |
|---|---|---|---|
| **Victron SmartSolar 150/70** | revendeurs Victron FR / DE | ≈ 430–520 € | Référence (config 15 kWh) — 2 strings 3×425 W, 70 A, profil Li custom 54,6 V via BT, VE.Direct |
| Victron SmartSolar 150/35 | idem | ≈ 240–290 € | Config de départ 4 kWh (1 string, 35 A) — cumulable avec un 2ᵉ contrôleur ensuite |
| Victron SmartSolar 250/100 | idem | ≈ 620–750 € | Champ > 4 kWc — au-delà du besoin |
| Victron SmartSolar 100/20-48 | idem | ≈ 110–140 € | Marge Voc quasi nulle à 48 V (100 V max PV) — seulement si panneaux 60 cellules |
| MPPT générique 48 V « Li » 30–40 A | AliExpress | ≈ 60–100 € | ⚠ La plupart ne règlent pas l'absorption à 54,6 V précisément (préréglages LiFePO4 58,4 V) et les « MPPT » à <50 € sont souvent des PWM déguisés — à éviter sur du NMC 13s |

## 4. Panneaux PV (string 3 × série pour 150/35)

| Produit | Source | Prix indicatif | Avis |
|---|---|---|---|
| Panneau rigide 425 W (108 demi-cellules, Voc ≈ 39 V) | grossistes FR (au détail) | ≈ 90–130 €/pce | 3 en série : ~1275 Wc, Voc froid ≈ 128 V < 150 V ✓ |
| Panneau pliable 400 W « valise » | AliExpress / Amazon | ≈ 200–350 €/pce | Format tournée/itinérance, Voc variable selon modèle — recalculer le string |

## 5. Matériel compatible (protection + connectique DC)

| Produit | Source | Prix indicatif | Rôle |
|---|---|---|---|
| Fusible classe T / NH 350 A + porte-fusible | TME / victron-shop | ≈ 40–80 € | Départ bus → onduleurs (pics 275 A, ≈ 303 A pour 2× MultiPlus-II) |
| Barre bus cuivre 250 A (2× + et −) | AliExpress / TME | ≈ 20–40 € | Nœud bus 48 V |
| Sectionneur DC 400 A (coupe-batterie) | AliExpress / Blue Sea | ≈ 25–80 € | Isolement onduleurs + précharge |
| Câble 70 mm² souple + cosses M8/M10 | grossiste élec FR | ≈ 12–18 €/m | Tronçon bus → onduleurs |
| Fusibles MEGA/Midi 32–40 A + porte-fusible | AliExpress / 12voltplanet | ≈ 8–15 € | Arrivée de chaque pack sur le bus |
| Résistance précharge 100 Ω / 25 W (alu châssis) | AliExpress / TME | ≈ 3–8 € | Précharge condensateurs onduleur |
| Anderson SB50 gris (paire) | AliExpress / batterie-shop | ≈ 5–10 € | Connecteur bus 48 V par pack/carte |
| XT60/XT90 | AliExpress | ≈ 2–6 € | Sorties chargeurs génériques |
| Câble souple 6 mm² rouge/noir (H07V-K) | grossiste élec FR | ≈ 1,5–2,5 €/m | Bus 20 A |
| Fusible PV 15 A 1000 V DC + porte-fusible 10×38 | AliExpress / TME | ≈ 8–15 € | Protection string PV |
| Sectionneur PV DC 2P 1000 V | AliExpress | ≈ 15–25 € | Isolement champ PV |

## 6. Budgets indicatifs

**Config A — sound system 10 kW crête / banc 15 kWh (recommandée)** :

| Poste | Choix | Prix |
|---|---|---|
| Onduleurs + chargeur + transfert | 2× MultiPlus-II 48/3000/35-32 | ≈ 1200 € |
| Chargeur PV | SmartSolar 150/70 | ≈ 470 € |
| Panneaux | 6 × 425 W rigides (2 strings) | ≈ 660 € |
| Protection + connectique DC (classe T, 70 mm², barres) | (§5) | ≈ 250 € |
| **Total** | | **≈ 2580 €** |

**Config B — départ 4 kWh / pics ≤ 5 kW (évolutive vers A)** :

| Poste | Choix | Prix |
|---|---|---|
| Onduleur + chargeur + transfert | 1× MultiPlus-II 48/3000/35-32 | ≈ 600 € |
| Chargeur PV | SmartSolar 150/35 | ≈ 260 € |
| Panneaux | 3 × 425 W rigides | ≈ 330 € |
| Protection + connectique DC | (§5) | ≈ 150 € |
| **Total** | | **≈ 1340 €** |

Le 2ᵉ MultiPlus-II, le passage 150/35 → 150/70 (ou 2ᵉ contrôleur) et le
2ᵉ string s'ajoutent ensuite sans rien jeter.

**Config C — budget tournée** (hybride 6 kW tout-en-un AliExpress + panneaux,
MPPT et chargeur intégrés) : **≈ 1100–1400 €** — à réserver aux usages
surveillés, après validation banc du réglage 54,6 V ; ne tient pas les vrais
pics 10 kW.

## Sources

- [Cotek France — convertisseurs pur sinus](https://www.cotek-france.fr/en/pure-sine-wave-inverters)
- [lerobuste.fr — SK-1500-248](https://lerobuste.fr/products/convertisseur-48v-220v-pur-sinus-sortie-1500-watts-max-cotek)
- [ecodirect — Cotek SK1500-248](https://www.ecodirect.com/Cotek-SK1500-248-1500W-48V-Pure-Sine-Inverter-p/cotek-sk1500-248-schuko.htm)
- [Mean Well NPB series (datasheet, NPB-450/750/1200)](https://www.meanwell.com/Upload/PDF/NPB,NPP-E.pdf)
- [AliExpress — chargeur 13S 54,6 V 10 A](https://fr.aliexpress.com/item/1005003960060740.html)
- [AliExpress — chargeur 13S 54,6 V 5 A OLED](https://fr.aliexpress.com/i/1005003921712660.html)
- [AliExpress — onduleurs pur sinus](https://fr.aliexpress.com/w/wholesale-onduleur-pur-sinus-1000w.html)
- [Victron MultiPlus (800 VA–3 kVA)](https://www.victronenergy.com/inverters-chargers/multiplus-12v-24v-48v-800va-3kva)
- [innpo.fr — MultiPlus 48/1200/13-16](https://innpo.fr/onduleurs-chargeurs/onduleurchargeur-victron-multiplus-481200-1316.html)
- [batterie-solaire.com — MultiPlus 48/800/9-16](https://www.batterie-solaire.com/onduleur-chargeur-multiplus-800va-48-800-9-16-victron-c2x26491513)
- [Studer Xtender XTM](https://studer-innotec.com/xtm/)
- [ERM Energies — XTS 1400-48](https://www.erm-energies.com/studer-xtender/263-xts-1400-48-4250730211078.html)
- [Victron SmartSolar 100/20](https://www.victronenergy.com/solar-charge-controllers/smartsolar-mppt-75-10-75-15-100-15-100-20)
- [Victron SmartSolar 150/35](https://www.victronenergy.com/solar-charge-controllers/smartsolar-150-35)
- [DIY Solar Forum — 100/20 à 48 V, limites](https://diysolarforum.com/threads/victron-100-20-smart-solar.79875/)
