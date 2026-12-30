# Binova Finance Calculator

**Open-Source 6-Module Indonesian CFO Calculator + Public AI Skill**
*By [Binova Institute](https://binovainstitute.com/) (PT Inovasi Berdampak Besar)*

[![License: Apache 2.0](https://img.shields.io/badge/Code_License-Apache_2.0-blue.svg)](LICENSE)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/Framework_License-CC_BY--SA_4.0-lightgrey.svg)](LICENSE-CONTENT)
[![Live Web App](https://img.shields.io/badge/Live_App-binovainstitute.com%2Ffinance--calculator-059669.svg)](https://binovainstitute.com/finance-calculator/)
[![3-in-1 Companion Pack](https://img.shields.io/badge/Download-3--in--1_Companion_Pack_(GDrive)-0f2b46.svg)](https://drive.google.com/drive/folders/14wFQFKnKBg8SzhnsBekR6UiS8m8lUDwT)

## 3-in-1 Companion Pack (PDF, Offline HTML App & Google Sheet)

Unduh atau salin langsung seluruh paket **Binova Finance Calculator v1.1.0 (3-in-1 Pack)** dari folder Google Drive resmi:

- **Folder Lengkap (3-in-1 Pack):** [Binova Finance Calculator v1.1.0 (3-in-1 Pack) di Google Drive](https://drive.google.com/drive/folders/14wFQFKnKBg8SzhnsBekR6UiS8m8lUDwT)
- **Fillable PDF Workbook (CC BY-SA 4.0):** [Binova_Finance_Calculator_Workbook_v1.1.0.pdf](https://drive.google.com/file/d/1Hx5pjmze3_DYf-R7XNyjFnAbycDiat3d/view?usp=drivesdk) (3 halaman A4: matriks rumus & ambang keputusan, lembar kerja boardroom 35 kolom interaktif AcroForm, dan protokol handoff Binova Cash Parser)
- **Offline Single-File HTML App (Apache-2.0):** [Binova_Finance_Calculator_App_v1.1.0.html](https://drive.google.com/file/d/1kKtOq2H9GUxJsHyAtIDDjgFZar56u-xs/view?usp=drivesdk) (100% lokal tanpa CDN, paritas 30/30 tes dengan `scripts/finance_calculator.py`, Import JSON Cash Parser, mode privasi Ratio-Only `Mask Rp`, ID/EN, Dark Mode)
- **Google Sheet 8-Tab (CC BY-SA 4.0):** [Binova Finance Calculator v1.1.0 - 6-Module CFO Workbook](https://docs.google.com/spreadsheets/d/1w2QCE0fZuy0CfzWDSlQGSk-6zjXI6pBH4r9QZktANbI/edit) (100% rumus native tanpa Apps Script, siap *File -> Make a copy*)

## English Overview

**Binova Finance Calculator** is a zero-dependency deterministic CFO calculation engine and Public AI Skill covering 6 daily boardroom decisions for Indonesian mid-market companies:

1. **Pricing Architect & Discount Trap:** Exact required volume jump to offset discounts, COGS inflation compensation, and Good/Better/Best 3-tier pricing.
2. **Cash Conversion Cycle (CCC):** DIO, DSO, DPO, cash locked in working capital, and cash freed by shaving days off DSO or DIO/DPO.
3. **Hiring Audit & Labor Efficiency Ratio (LER):** Indonesian total employer burden (THR, BPJS, overhead 1.25x to 1.35x) and incremental Gross Margin required per hire.
4. **Debt Capacity & DSCR Stress-Test:** Annuity PMT installment, normal DSCR, -25% EBITDA stress DSCR, and maximum safe loan ceiling.
5. **Expansion Break-Even & Payback:** Monthly BEP plus Bear (-30%), Base, and Bull (+20%) payback months.
6. **Cash Runway & Crisis Burn Rate:** Survival runway under 0% to 100% revenue drops plus minimum monthly OpEx cut needed to break even.

## Ringkasan Bahasa Indonesia

**Binova Finance Calculator** adalah mesin hitung CFO deterministik tanpa dependensi eksternal beserta Public AI Skill yang mencakup 6 keputusan keuangan harian direksi perusahaan menengah Indonesia, terkalibrasi dengan 5 benchmark industri dan 4 preset perusahaan terbuka BEI (NAYZ, TAYS, ENAK, MTDL).

- Gunakan langsung di browser secara 100% lokal: **[binovainstitute.com/finance-calculator/](https://binovainstitute.com/finance-calculator/)**
- Unduh paket 3-in-1 (Fillable PDF, Offline HTML App, Google Sheet): **[Folder Google Drive v1.1.0](https://drive.google.com/drive/folders/14wFQFKnKBg8SzhnsBekR6UiS8m8lUDwT)**
- Sambungkan langsung dari output JSON **[Binova Cash Parser](https://github.com/binovainstitute/binova-cash-parser)** lewat flag `--from-cash-parser`.

## Quick Start (CLI)

```bash
# Run all 6 CFO modules on a built-in preset
python3 scripts/finance_calculator.py --preset nayz --all --pretty

# Pipe directly from Binova Cash Parser JSON output
python3 scripts/finance_calculator.py --from-cash-parser examples/sample_cash_parser_handoff.json --pretty

# Privacy-masked ratio output (zero Rupiah figures exposed)
python3 scripts/finance_calculator.py --preset mtdl --all --mask --pretty
```

## Dual License

- **Code (`scripts/`, `tests/`, Offline HTML App):** Apache License 2.0 ([LICENSE](LICENSE))
- **Framework, Skill, PDF Workbook, Google Sheet & Documentation (`SKILL.md`, `references/`, `README.md`):** Creative Commons Attribution-ShareAlike 4.0 International ([LICENSE-CONTENT](LICENSE-CONTENT))

## Binova Open-Source Ecosystem / Ekosistem Open-Source Binova

- [binova-cash-parser](https://github.com/binovainstitute/binova-cash-parser): Indonesian bank statement CSV/TSV parser & cashflow reconciler ([Web Tool](https://binovainstitute.com/cash-parser/))
- [binova-finance-calculator](https://github.com/binovainstitute/binova-finance-calculator): 6-module deterministic CFO finance calculator ([Web Tool](https://binovainstitute.com/finance-calculator/))
- [binova-geo-radar](https://github.com/binovainstitute/binova-geo-radar): 6-factor empirical GEO/AEO & blind AI visibility engine ([Web Tool](https://binovainstitute.com/geo-radar/))
- [financial-decision-canvas](https://github.com/binovainstitute/financial-decision-canvas): **Financial Decision Canvas** (5 Gates capital & business decision framework)
- [financial-review-canvas](https://github.com/binovainstitute/financial-review-canvas): **Financial Review Canvas** (trailing financial statement diagnostic)
- [business-simulator](https://github.com/binovainstitute/business-simulator): Monte Carlo & synthetic customer business simulator
- [Binova Boardroom Pack](https://binovainstitute.com/boardroom-pack/): Complete executive framework & tool suite
