# Bareboat Yacht & Catamaran Charter Statutory Fees & Cost Dataset (2026–2027)

Open, machine-readable reference dataset (**JSON + CSV**) documenting verified 2026–2027 statutory cruising taxes, marine national park permits, official marina tariffs (including multihull surcharges), mandatory charter base extras, damage waivers, and audited true all-in weekly budgets across **10 major global bareboat sailing grounds**.

- **Interactive Crew-Split Calculator (5 languages):** [English](https://bareboatcost.com/) · [Deutsch](https://bareboatcost.com/de/) · [Français](https://bareboatcost.com/fr/) · [Italiano](https://bareboatcost.com/it/) · [Nederlands](https://bareboatcost.com/nl/)
- **Live Open JSON API (Zero-Auth, HTTPS, CORS `*`):** [`https://bareboatcost.com/data/bareboat-cost-index-2026.json`](https://bareboatcost.com/data/bareboat-cost-index-2026.json)
- **Live Open CSV Table:** [`https://bareboatcost.com/data/bareboat-cost-index-2026.csv`](https://bareboatcost.com/data/bareboat-cost-index-2026.csv)
- **Structured Guide for LLMs (`llms.txt`):** [`https://bareboatcost.com/llms.txt`](https://bareboatcost.com/llms.txt)
- **Dataset Version:** `2026.12.25-prod-audited` (primary statutory sources verified `2026-12-25`)
- **Licenses:** `MIT` (scripts & documentation in [`LICENSE`](LICENSE)) · `CC BY 4.0` (dataset files in `data/`, see [`DATA_LICENSE`](DATA_LICENSE))

---

## Why This Dataset Exists

Headline yacht charter quotes typically show only the weekly vessel hire. On bareboat charters (which carry **0% APA**, unlike crewed MYBA charters at 25%–35%), real check-in and on-water expenses routinely add **+13% to +34%** above the advertised boat price through transit logs, outboard rentals, non-refundable damage waivers, mandatory statutory cruising taxes, marine national park tickets, and +45% to +100% catamaran marina surcharges.

Every numeric field in `data/bareboat-cost-index-2026.json` explicitly declares its `data_confidence`:

- **`verified_statutory`** — Official government, tax-authority, customs, national-park, municipal, or official marina-network tariff verified directly against primary portals on `2026-12-25`.
- **`market_estimate`** — 2026–2027 weekly base hire, transit log, outboard, damage waiver, fuel, water, and skipper market ranges synthesized across major bareboat charter fleets.

---

## 10 Sailing Grounds — 2026–2027 Audited Summary

All example totals below represent a 7-day bareboat charter excluding crew groceries (`advertised_base_eur + hidden_extras_total_eur = true_all_in_eur`).

| Sailing Ground | Primary Base | Peak 41ft Mono Base | Peak 42ft Cat Base | Cat Marina Surcharge | Example Scenario All-In (Base + Extras) | Per Person | Hidden Markup | Key Verified Statutory Fees |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Croatia — Split & Dalmatia** | ACI Split / Kaštela | €4,400 | €8,600 | +100% | **€10,756** (€8,600 + €2,156) | €1,345 | +25.1% | eVisitor €1.33/adult/night (or €65.03/8d 12–15m); ACI Peak Cat €216–€314/n; Kornati NP €95/d online (€190 on-site) |
| **Croatia — Dubrovnik & Mljet** | ACI Dubrovnik | €4,600 | €8,900 | +100% | **€11,200** (€8,900 + €2,300) | €1,400 | +25.8% | eVisitor €1.33/adult/night; ACI Dubrovnik +30% Fri–Sat surcharge; Mljet NP €25/adult peak |
| **Greece — Cyclades** | Alimos (Athens) / Lavrion | €4,200 | €8,500 | +65% | **€5,083** (€4,200 + €883) | €847 | +21.0% | AADE e-TEPAI €33/mo (10–12m) or €8/m/mo (>12m, -25% commercial); 24% VAT on bareboat contracts |
| **Greece — Ionian** | D-Marin Lefkas / Gouvia | €4,050 | €8,100 | +70% | **€9,213** (€8,100 + €1,113) | €1,152 | +13.7% | AADE e-TEPAI; low municipal village quays (€15–€30/n) vs private marinas |
| **Greece — Saronic Gulf** | Alimos (Athens) | €4,100 | €8,300 | +65% | **€3,708** (€2,900 + €808, shoulder) | €618 | +27.9% | AADE e-TEPAI; town quays €18–€45/n |
| **British Virgin Islands** | Road Town / Nanny Cay | €7,600 | €11,500 | +50% | **€13,374** (€11,500 + €1,874) | €1,672 | +16.3% | Cruising Permit $4/pax/d ($16 foreign-based); BVI NPT $160/wk (up to 8 pax); Env Levy $10/pax |
| **Sardinia & S. Corsica** | Portisco / Olbia / Bonifacio | €4,800 | €9,800 | +85% | **€11,714** (€9,800 + €1,914) | €1,464 | +19.5% | La Maddalena NP permit (-40% sailboat, -5% PagoPA, +40% on-water fine); Bonifacio €0.88/pax/n |
| **Balearics (Mallorca / Menorca)** | Port de Palma | €4,900 | €10,200 | +80% | **€12,241** (€10,200 + €2,041) | €1,530 | +20.0% | PortsIB Posidonia eco-buoys €36.30 (12m) / €53.24 (15m); Cabrera NP free nav + mandatory buoy |
| **French Polynesia** | Marina Apooiti (Raiatea) | €6,500 | €10,800 | +55% | **€12,202** (€10,800 + €1,402) | €1,525 | +13.0% | Bora Bora BBMS lagoon mooring 4,000 XPF (~€33.50/night); holding tank legally mandatory |
| **Seychelles** | Eden Island (Mahé) | €5,800 | €9,600 | +45% | **€11,720** (€9,600 + €2,120) | €1,465 | +22.1% | Sustainability Levy SCR 100/pax/n (~€6.58); SPGA park entry SCR 200–300/pax + buoy SCR 250/n |

---

## 6 Audited Head-to-Head Comparisons (`vs_pairs`)

| Comparison | Option A (All-In / Per Pax) | Option B (All-In / Per Pax) | Delta | Key Finding |
| --- | --- | --- | ---: | --- |
| **42ft Catamaran vs 41ft Monohull (Split, Shoulder, 8 pax)** | **€7,776** (€972/pax) | **€4,420** (€553/pax) | +€3,356 (+€419/pax) | ACI +100% multihull berth surcharge & twin-engine diesel compound the base gap |
| **Croatia Split vs Greece Ionian (Peak, 42ft Cat, 8 pax)** | **€10,756** (€1,345/pax) | **€9,213** (€1,152/pax) | +€1,543 (+€193/pax) | Base prices sit €500 apart, but ACI marinas (€244/n) vs Greek quays widen the gap to €1,543 |
| **Greece Cyclades vs Greece Ionian (Peak, 41ft Mono, 6 pax)** | **€5,093** (€849/pax) | **€4,821** (€804/pax) | +€272 (+€45/pax) | Nearly identical cost; decision is Meltemi wind (20–35 kt) vs calm family sailing |
| **Self-Skippered vs Skippered (Split, Shoulder, 42ft Cat, 6 guests)** | **€7,758** (€1,293/pax) | **€9,629** (€1,605/pax) | +€1,871 (+€312/guest) | True skipper cost includes daily fee (€1,470) + meals (~€245) + tourist tax + 10% tip (~€147) |
| **July Peak vs May/Sept Shoulder (Split, 42ft Cat, 8 pax)** | **€10,756** (€1,345/pax) | **€7,776** (€972/pax) | -€2,980 (-€373/pax) | Shifting to shoulder cuts €2,980 with lower ACI berth tiers & fewer berth queues |
| **6 ACI Marinas vs 1 Marina + 2 Buoys + 3 Anchorages (Split Peak Cat)** | **€11,358** (€1,420/pax) | **€10,268** (€1,284/pax) | -€1,090 (-€136/pax) | Full ACI marinas burn €1,464/week in dockage alone on a peak-season catamaran |

---

## Primary Official Statutory Sources

All `verified_statutory` entries link directly to primary official portals:

- **Croatia Nautical Tourist Tax (eVisitor):** <https://nautika.evisitor.hr/>
- **Croatia Navigation Vignette (eNautika):** <https://enautika.pomorstvo.hr/>
- **ACI Marinas Croatia Official Price Lists:** <https://aci-marinas.com/>
- **NP Kornati & NP Mljet Official Tariffs:** <https://www.np-kornati.hr/> · <https://np-mljet.hr/>
- **Greece AADE e-TEPAI Cruising Tax:** <https://www1.aade.gr/aadeapps2/etepai/>
- **BVI National Parks Trust (NPT):** <https://www.bvinpt.org/>
- **La Maddalena Archipelago National Park (Italy):** <https://autorizzazioni.lamaddalenapark.it/>
- **Port de Plaisance de Bonifacio (Corsica):** <https://bonifacio-marina.corsica/>
- **PortsIB Balearics Posidonia Eco-Buoys & Atlas:** <https://reservas.portsib.es/> · <https://atlasposidonia.com/>
- **Seychelles SPGA & Ministry of Finance Levy:** <https://www.spga.gov.sc/> · <https://www.finance.gov.sc/>

---

## Quick Start & Verification

Verify schema integrity, JSON/CSV parity, and exact line-item sums with Python 3 (zero third-party dependencies):

```bash
python3 scripts/verify_dataset.py
```

Or fetch the live open JSON directly from any browser or script (`CORS: *`, no API key):

```bash
curl -s https://bareboatcost.com/data/bareboat-cost-index-2026.json | jq '.sailing_grounds[] | {id, all_in: .true_all_in_summary_example_eur.true_all_in_eur}'
```

---

## Citation & Attribution

Dataset files in `data/` are licensed under **CC BY 4.0**. If you use this dataset in an app, study, article, or agent workflow, please link back to [BareboatCost](https://bareboatcost.com/).

```bibtex
@dataset{bareboatcost_2026,
  author    = {{BareboatCost / JLS Corp}},
  title     = {{Bareboat Yacht \& Catamaran Charter Statutory Fees \& True All-In Cost Dataset (2026--2027)}},
  year      = {2026},
  version   = {2026.12.25-prod-audited},
  url       = {https://bareboatcost.com/data/bareboat-cost-index-2026.json}
}
```
