# Simulations ngspice du 3 décembre 2026

Bancs ngspice-47 (mode batch) cités dans l'[audit](../../docs/audit/2026-12-02-audit.md),
§ 2. Ce sont des **estimations de simulation, pas des mesures** : les
modèles sont comportementaux et rien n'a été vérifié sur une carte.

Scripts sous `GPL-3.0-or-later` ; netlists, journaux et résultats sous
`CC-BY-SA-4.0`.

## Contenu

| Dossier | Contenu |
|---|---|
| `src/` | Générateurs (`gen_buck.py`, `gen_rail.py`) et analyseurs (`ana_buck.py`, `ana_fb.py`, `ana_rail.py`, `budget_rail.py`). Les hypothèses et les sources de chaque valeur sont en tête des générateurs. |
| `buck/` | Buck U9 (LM5163QDDARQ1) : 12 bancs à 39, 48 et 54,6 V, 5, 50 et 300 mA. `results.csv`, `fb_ripple.txt`. |
| `sens/` | Sensibilité de l'ondulation sur FB à la valeur de C23 (6 bancs). `results.txt`. |
| `rail/` | Rail isolé « +3.3V » (VPS8505 → TR1 → D5/D9) : 144 bancs, VCC de 2,97 à 5,5 V, R6/R7 à 50 Ω (`r50`) ou ≈ 0 Ω (`r0`), charge de 0 à 160 mA. `results.csv`, `budget.txt`. |

Chaque banc a sa netlist (`.cir`) et son journal ngspice (`.cir.log`).
Les formes d'onde brutes (`.dat`, 1,3 Go) ne sont pas dans le dépôt :
elles se régénèrent. Les datasheets utilisées ne sont pas redistribuées.

## Rejouer

```sh
cd buck
python3 ../src/gen_buck.py .           # réécrit les .cir
for f in *.cir; do ngspice -b "$f" > "$f.log" 2>&1; done
python3 ../src/ana_buck.py . > results.csv
```

Même schéma pour `rail/` avec `gen_rail.py` et `ana_rail.py`, puis
`budget_rail.py results.csv` pour le tableau par scénario de charge.

## Limites

- **Buck** : modèle à temps d'allumage constant écrit pour ce banc (pas
  le modèle TI), comparateur idéal et sans bruit, pas de saturation de
  L1, pas de dispersion des composants hors C23.
- **Rail** : modèle push-pull à commutateurs. Hypothèses non sourcées :
  fuite de TR1 (k = 0,999), Vf des LED à 2,0 V. Le courant des
  sous-cartes sur H23–H26 n'est pas compté.
- Les bancs datent d'avant le passage de R6/R7 à 0 Ω : les cas `r0`
  correspondent au schéma actuel, les cas `r50` à l'ancien.
- Tolérances, démarrage du rail et température : non simulés.
