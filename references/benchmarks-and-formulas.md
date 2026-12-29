# Benchmarks & Formulas Reference (Binova Finance Calculator)

## 1. Indonesian Industry Benchmarks
| Industry Key | Label | Gross Margin (%) | CCC (Days) | LER (x) | Min DSCR (x) |
| --- | --- | --- | --- | --- | --- |
| `consumer` | Consumer / Makanan Sehat | 30% to 45% | 25 to 55 | 2.5x to 4.0x | 1.50x |
| `manufaktur` | Manufaktur FMCG | 22% to 35% | 45 to 85 | 2.2x to 3.5x | 1.35x |
| `fnb` | F&B Multi-Outlet | 55% to 68% | -10 to 20 | 2.0x to 3.0x | 1.35x |
| `distributor` | Distributor B2B | 8% to 16% | 30 to 65 | 3.0x to 5.0x | 1.25x |
| `jasa` | Jasa B2B / Agensi | 45% to 65% | 20 to 45 | 2.2x to 3.5x | 1.50x |

## 2. Core Deterministic Formulas
- **Pricing:** `requiredVolumeIncreasePct = ((gmUnit / gmDiscUnit) - 1) * 100`; `priceCompKeepRpPct = ((newCogs - cogs) / price) * 100`; `priceCompKeepGmPct = cogsRisePct`.
- **CCC:** `DIO = (inv / cogsYear) * 365`; `DSO = (ar / revYear) * 365`; `DPO = (ap / cogsYear) * 365`; `CCC = DIO + DSO - DPO`.
- **LER:** `addPayroll = newHires * baseSalary * burdenFactor`; `LER_after = gmMonth / (payrollNow + addPayroll)`.
- **DSCR:** `PMT = loan * (r * (1+r)^n) / ((1+r)^n - 1)` where `r = (ratePct/100)/12`; `DSCR = ebitdaMonth / totalDebtMonth`; `DSCR_stress = (ebitdaMonth * 0.75) / totalDebtMonth`.
- **Payback:** `BEP = addFixedMonth / (cmPct/100)`; `net_base = baseRevMonth * cmRate - addFixedMonth`; `Bear = 0.7x`, `Bull = 1.2x`; `Payback = capex / net`.
- **Runway:** `revCrisis = revMonth * (1 - dropPct/100)`; `burnCrisis = max(0, fixedOpex - revCrisis * gmRate)`; `runway = cash / burnCrisis`.
