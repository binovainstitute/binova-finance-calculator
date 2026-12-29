---
name: binova-finance-calculator
description: Open-source 6-module Indonesian CFO Finance Calculator (Pricing & Discount Trap, Cash Conversion Cycle / CCC, Hiring & Labor Efficiency Ratio / LER, Debt & DSCR Stress-Test, Expansion Break-Even & Bear/Base/Bull Payback, and Cash Runway). Use when running deterministic CFO calculations, stress-testing discounts/COGS/debt/hiring/CapEx, piping baseline JSON from binova-cash-parser, or deciding whether to escalate to Financial Review Canvas or Financial Decision Canvas.
---

# Binova Finance Calculator (Public AI Skill)

**Bilingual Standard (English + Bahasa Indonesia)** | **Version:** `1.1.0` | **License:** Apache-2.0 (Code) & CC BY-SA 4.0 (Framework)
**Live Browser-Local App:** `https://binovainstitute.com/finance-calculator/`

## Purpose / Tujuan
Provide 100% deterministic, zero-hallucination CFO financial diagnostics across 6 core mid-market modules calibrated to Indonesian industry benchmarks (`consumer`, `manufaktur`, `fnb`, `distributor`, `jasa`), with direct JSON handoff from `binova-cash-parser`.

## Mandatory Execution Protocol (Anti-Hallucination Rule)
1. **Never calculate PMT installments, discount volume multipliers, CCC days, LER, Payback, or Runway by hand in prose.** Always invoke `scripts/finance_calculator.py` so every figure, benchmark verdict (`sehat`, `waspada`, `kritis`), and stress-test ratio is computed deterministically.
2. **Respect Module Units Strictly:**
   - `pricing`: Full Rupiah per unit (`price`, `cogs`) and unit count (`volume`).
   - `ccc`, `ler`, `dscr`, `payback`, `runway`: **Million Rupiah (Juta Rp)** (e.g., `1000` = Rp1 Billion).
3. **JSON Input Schemas (`--input-json`):**
   - For `--module <name>`: accepts either a flat parameter object (`{"price": 35000, ...}`) or a module-keyed object (`{"pricing": {"price": 35000, ...}}`).
   - For `--all`: accepts a module-keyed object (`{"pricing": {...}, "dscr": {...}}`); omitted modules default to the selected `--preset`.
   - Invalid files, malformed JSON, non-object payloads, or out-of-range `--drop-pct` (must be `0` to `100`, default `30.0`) exit cleanly with code `2` and a single-line error message on stderr.
4. **Privacy Mode (`--mask`):** Whenever the user wants to share outputs externally without revealing Rupiah amounts, pass `--mask` to strip all `*Rp` fields and return only `ratioMetrics` (ratios, percentages, days, months; note `priceCompKeepRpPct` is a percentage ratio, not a Rupiah amount) plus verdicts. When combined with `--from-cash-parser`, `--mask` also strips the `handoff` nominal block and returns only the masked Runway audit object.
5. **Seamless Bridge from `binova-cash-parser`:** Pipe `binova-cash-parser` JSON output directly into `--from-cash-parser -` for instant Runway stress-testing without manual data re-entry.

## Quick CLI Commands
```bash
# Run all 6 CFO modules on a built-in BEI preset (nayz, tays, enak, mtdl, custom)
python3 scripts/finance_calculator.py --preset nayz --all --pretty

# Run a single module with custom JSON parameters
python3 scripts/finance_calculator.py --module dscr --industry manufaktur --input-json loan.json --pretty

# Pipe directly from binova-cash-parser into Runway stress-test (-30% revenue drop)
python3 ../binova-cash-parser/scripts/parse_statement.py statement.csv | python3 scripts/finance_calculator.py --from-cash-parser - --drop-pct 30 --pretty

# Privacy-masked ratio output (zero Rupiah figures exposed)
python3 scripts/finance_calculator.py --preset tays --all --mask --pretty
```

## Ecosystem Escalation Matrix
- **Pricing / Margin Trap (`kritis` / `waspada`):** Escalate to **Business Simulator** (`business-simulator`) to test willingness-to-pay before repricing.
- **CCC / DSCR / Runway Stress (`kritis` / `waspada`):** Escalate to **Financial Review Canvas** (`financial-review-canvas`) for a full P&L, Balance Sheet, and Cash Flow diagnostic.
- **Hiring (LER) / Expansion CapEx (Payback):** Escalate to **Financial Decision Canvas** (`financial-decision-canvas`) to convert One-Way Door bets into reversible Two-Way Door pilots.
