#!/usr/bin/env python3
"""
Binova Finance Calculator (Deterministic Python Engine v1.1.0)
Open-source 6-module Indonesian CFO calculator (Pricing, CCC, LER, DSCR, Payback, Runway).
Zero external dependencies required (`python3 -I` clean-room verified).
License: Apache-2.0 (Binova Institute / PT Inovasi Berdampak Besar)
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

BENCHMARKS: Dict[str, Dict[str, Any]] = {
    "consumer": {"label": "Consumer / Makanan Sehat", "gm": [30.0, 45.0], "ccc": [25.0, 55.0], "ler": [2.5, 4.0], "dscr": 1.5},
    "manufaktur": {"label": "Manufaktur FMCG", "gm": [22.0, 35.0], "ccc": [45.0, 85.0], "ler": [2.2, 3.5], "dscr": 1.35},
    "fnb": {"label": "F&B Multi-Outlet", "gm": [55.0, 68.0], "ccc": [-10.0, 20.0], "ler": [2.0, 3.0], "dscr": 1.35},
    "distributor": {"label": "Distributor B2B", "gm": [8.0, 16.0], "ccc": [30.0, 65.0], "ler": [3.0, 5.0], "dscr": 1.25},
    "jasa": {"label": "Jasa B2B / Agensi", "gm": [45.0, 65.0], "ccc": [20.0, 45.0], "ler": [2.2, 3.5], "dscr": 1.5},
}

PRESETS: Dict[str, Dict[str, Any]] = {
    "nayz": {
        "name": "PT Hassana Boga Sejahtera Tbk (NAYZ)",
        "industry": "consumer",
        "data": {
            "pricing": {"price": 35000, "cogs": 24150, "volume": 83300, "discountPct": 10, "cogsRisePct": 6},
            "ccc": {"revYear": 35000, "cogsYear": 24160, "inv": 4200, "ar": 1030, "ap": 1900, "cutDays": 12},
            "ler": {"gmMonth": 903, "payrollNow": 420, "newHires": 3, "baseSalary": 8, "burdenFactor": 1.3},
            "dscr": {"ebitdaMonth": 280, "oldDebtMonth": 95, "newLoan": 1500, "ratePct": 12, "tenorMonths": 36},
            "payback": {"capex": 850, "addFixedMonth": 45, "cmPct": 31, "baseRevMonth": 260},
            "runway": {"cash": 2780, "revMonth": 2916, "gmPct": 31, "fixedOpex": 1020, "dropPct": 30},
        },
    },
    "tays": {
        "name": "PT Jaya Swarasa Agung Tbk (TAYS)",
        "industry": "manufaktur",
        "data": {
            "pricing": {"price": 12000, "cogs": 8880, "volume": 1375000, "discountPct": 8, "cogsRisePct": 7},
            "ccc": {"revYear": 198000, "cogsYear": 146500, "inv": 45010, "ar": 28500, "ap": 21000, "cutDays": 15},
            "ler": {"gmMonth": 4290, "payrollNow": 2150, "newHires": 8, "baseSalary": 7.5, "burdenFactor": 1.3},
            "dscr": {"ebitdaMonth": 1450, "oldDebtMonth": 920, "newLoan": 8000, "ratePct": 11.5, "tenorMonths": 48},
            "payback": {"capex": 6500, "addFixedMonth": 180, "cmPct": 26, "baseRevMonth": 1850},
            "runway": {"cash": 11500, "revMonth": 16500, "gmPct": 26, "fixedOpex": 4650, "dropPct": 25},
        },
    },
    "enak": {
        "name": "PT Champ Resto Indonesia Tbk (ENAK)",
        "industry": "fnb",
        "data": {
            "pricing": {"price": 68000, "cogs": 24800, "volume": 1838000, "discountPct": 12, "cogsRisePct": 5},
            "ccc": {"revYear": 1500000, "cogsYear": 546930, "inv": 62000, "ar": 18500, "ap": 96000, "cutDays": 7},
            "ler": {"gmMonth": 79420, "payrollNow": 34500, "newHires": 25, "baseSalary": 6.5, "burdenFactor": 1.28},
            "dscr": {"ebitdaMonth": 15800, "oldDebtMonth": 7400, "newLoan": 45000, "ratePct": 10.5, "tenorMonths": 48},
            "payback": {"capex": 2400, "addFixedMonth": 135, "cmPct": 63.5, "baseRevMonth": 380},
            "runway": {"cash": 68000, "revMonth": 125000, "gmPct": 63.5, "fixedOpex": 73500, "dropPct": 25},
        },
    },
    "mtdl": {
        "name": "PT Metrodata Electronics Tbk (MTDL)",
        "industry": "distributor",
        "data": {
            "pricing": {"price": 15000000, "cogs": 13770000, "volume": 150900, "discountPct": 3, "cogsRisePct": 4},
            "ccc": {"revYear": 27170000, "cogsYear": 24937000, "inv": 4100000, "ar": 4970000, "ap": 3250000, "cutDays": 10},
            "ler": {"gmMonth": 186045, "payrollNow": 52000, "newHires": 15, "baseSalary": 14, "burdenFactor": 1.32},
            "dscr": {"ebitdaMonth": 96000, "oldDebtMonth": 28000, "newLoan": 350000, "ratePct": 9.5, "tenorMonths": 36},
            "payback": {"capex": 12000, "addFixedMonth": 420, "cmPct": 18, "baseRevMonth": 5200},
            "runway": {"cash": 934160, "revMonth": 2264000, "gmPct": 8.2, "fixedOpex": 112000, "dropPct": 20},
        },
    },
    "custom": {
        "name": "Perusahaan Menengah (Custom)",
        "industry": "jasa",
        "data": {
            "pricing": {"price": 2500000, "cogs": 1250000, "volume": 400, "discountPct": 10, "cogsRisePct": 5},
            "ccc": {"revYear": 12000, "cogsYear": 6000, "inv": 450, "ar": 1800, "ap": 600, "cutDays": 15},
            "ler": {"gmMonth": 500, "payrollNow": 210, "newHires": 2, "baseSalary": 10, "burdenFactor": 1.3},
            "dscr": {"ebitdaMonth": 180, "oldDebtMonth": 45, "newLoan": 1000, "ratePct": 11.5, "tenorMonths": 36},
            "payback": {"capex": 600, "addFixedMonth": 35, "cmPct": 50, "baseRevMonth": 150},
            "runway": {"cash": 1200, "revMonth": 1000, "gmPct": 50, "fixedOpex": 440, "dropPct": 30},
        },
    },
}

VALID_MODULES = ("pricing", "ccc", "ler", "dscr", "payback", "runway")


def _resolve_benchmark(industry: str) -> Tuple[str, Dict[str, Any]]:
    key = industry if industry in BENCHMARKS else "consumer"
    return key, BENCHMARKS[key]


def _num(val: Any, default: float = 0.0, min_val: Optional[float] = 0.0, max_val: Optional[float] = None) -> float:
    if isinstance(val, bool) or val is None:
        n = default
    else:
        try:
            n = float(val)
        except (TypeError, ValueError):
            n = default
    if not math.isfinite(n):
        n = default
    if min_val is not None and n < min_val:
        n = min_val
    if max_val is not None and n > max_val:
        n = max_val
    return n


def _safe_round(val: Optional[float], digits: int = 2) -> Optional[float]:
    if val is None or not math.isfinite(val):
        return None
    return round(val, digits)


def compute_pricing(d: Dict[str, Any], industry: str = "consumer") -> Dict[str, Any]:
    if not isinstance(d, dict):
        raise ValueError("Input for module 'pricing' must be a JSON object")
    resolved_ind, bm = _resolve_benchmark(industry)
    price = _num(d.get("price"), 0.0, 0.0)
    cogs = _num(d.get("cogs"), 0.0, 0.0)
    volume = _num(d.get("volume"), 0.0, 0.0)
    discount_pct = _num(d.get("discountPct"), 0.0, 0.0, 100.0)
    cogs_rise_pct = _num(d.get("cogsRisePct"), 0.0, 0.0, 500.0)

    gm_unit = price - cogs
    gm_pct = (gm_unit / price) * 100.0 if price > 0 else 0.0
    gp_now = gm_unit * volume
    disc_price = price * (1.0 - discount_pct / 100.0)
    gm_disc_unit = disc_price - cogs
    gp_disc = gm_disc_unit * volume
    gp_drop_pct = ((gp_disc - gp_now) / gp_now) * 100.0 if gp_now > 0 else 0.0
    req_vol_pct = ((gm_unit / gm_disc_unit) - 1.0) * 100.0 if (gm_disc_unit > 0 and gm_unit > 0) else math.inf
    new_cogs = cogs * (1.0 + cogs_rise_pct / 100.0)
    gp_after_cogs_rise = (price - new_cogs) * volume
    price_comp_rp_pct = ((new_cogs - cogs) / price) * 100.0 if price > 0 else 0.0
    price_comp_gm_pct = cogs_rise_pct

    status, title = "sehat", "Margin Kuat & Tahan Tekanan"
    if price <= 0 or gm_disc_unit <= 0 or (volume > 0 and gp_after_cogs_rise <= 0) or req_vol_pct > 50 or gm_pct < bm["gm"][0]:
        status, title = "kritis", "Jebakan Margin: Laba Terancam Anjlok"
    elif volume <= 0:
        status, title = "waspada", "Isi Volume Penjualan untuk Mengukur Dampak Laba"
    elif req_vol_pct > 25 or discount_pct >= 10 or cogs_rise_pct >= 15:
        status, title = "waspada", "Waspada: Butuh Lonjakan Volume Tinggi"

    return {
        "module": "pricing",
        "industry": resolved_ind,
        "status": status,
        "title": title,
        "metrics": {
            "gmUnitRp": round(gm_unit, 2),
            "gmPct": round(gm_pct, 2),
            "gpNowRp": round(gp_now, 2),
            "gpAfterDiscountRp": round(gp_disc, 2),
            "gpDropPct": round(gp_drop_pct, 2),
            "requiredVolumeIncreasePct": _safe_round(req_vol_pct, 2),
            "gpAfterCogsRiseRp": round(gp_after_cogs_rise, 2),
            "priceCompKeepRpPct": round(price_comp_rp_pct, 2),
            "priceCompKeepGmPct": round(price_comp_gm_pct, 2),
            "tier3PricesRp": {"good": round(price * 0.92, 2), "better": round(price, 2), "best": round(price * 1.18, 2)},
        },
        "benchmark": {"industryLabel": bm["label"], "gmRangePct": bm["gm"]},
        "escalation": "Business Simulator" if status != "sehat" else None,
    }


def compute_ccc(d: Dict[str, Any], industry: str = "consumer") -> Dict[str, Any]:
    if not isinstance(d, dict):
        raise ValueError("Input for module 'ccc' must be a JSON object")
    resolved_ind, bm = _resolve_benchmark(industry)
    rev_year = _num(d.get("revYear"), 0.0, 0.0)
    cogs_year = _num(d.get("cogsYear"), 0.0, 0.0)
    inv = _num(d.get("inv"), 0.0, 0.0)
    ar = _num(d.get("ar"), 0.0, 0.0)
    ap = _num(d.get("ap"), 0.0, 0.0)
    cut_days = _num(d.get("cutDays"), 0.0, 0.0, 365.0)

    dio = (inv / cogs_year) * 365.0 if cogs_year > 0 else 0.0
    dso = (ar / rev_year) * 365.0 if rev_year > 0 else 0.0
    dpo = (ap / cogs_year) * 365.0 if cogs_year > 0 else 0.0
    ccc = dio + dso - dpo
    locked_cash_rp = (inv + ar - ap) * 1e6
    freed_cash_dso_rp = ((rev_year * 1e6) / 365.0) * cut_days
    freed_cash_dio_rp = ((cogs_year * 1e6) / 365.0) * cut_days
    zero_rev_anomaly = rev_year == 0 and ar > 0
    zero_cogs_anomaly = cogs_year == 0 and (inv > 0 or ap > 0)
    no_data_anomaly = rev_year == 0 and cogs_year == 0 and inv == 0 and ar == 0 and ap == 0

    status, title = "sehat", "Siklus Kas Efisien"
    if zero_rev_anomaly or ccc > bm["ccc"][1] + 20:
        status = "kritis"
        title = "Anomali: Ada Piutang Tanpa Omzet Tahunan" if zero_rev_anomaly else "Kas Tertahan Berat di Modal Kerja"
    elif no_data_anomaly:
        status, title = "waspada", "Data Belum Lengkap (Omzet & HPP Kosong)"
    elif zero_cogs_anomaly or ccc > bm["ccc"][1]:
        status = "waspada"
        title = "Periksa Data: Ada Stok/Utang Tanpa HPP" if zero_cogs_anomaly else "Modal Kerja Mulai Menyerap Kas"

    return {
        "module": "ccc",
        "industry": resolved_ind,
        "status": status,
        "title": title,
        "metrics": {
            "dioDays": round(dio, 2),
            "dsoDays": round(dso, 2),
            "dpoDays": round(dpo, 2),
            "cccDays": round(ccc, 2),
            "lockedCashRp": round(locked_cash_rp, 2),
            "freedCashDsoRp": round(freed_cash_dso_rp, 2),
            "freedCashDioDpoRp": round(freed_cash_dio_rp, 2),
        },
        "benchmark": {"industryLabel": bm["label"], "cccRangeDays": bm["ccc"]},
        "escalation": "Financial Review Canvas" if status != "sehat" else None,
    }


def compute_ler(d: Dict[str, Any], industry: str = "consumer") -> Dict[str, Any]:
    if not isinstance(d, dict):
        raise ValueError("Input for module 'ler' must be a JSON object")
    resolved_ind, bm = _resolve_benchmark(industry)
    gm_month = _num(d.get("gmMonth"), 0.0, 0.0)
    payroll_now = _num(d.get("payrollNow"), 0.0, 0.0)
    new_hires = _num(d.get("newHires"), 0.0, 0.0)
    base_salary = _num(d.get("baseSalary"), 0.0, 0.0)
    burden_factor = _num(d.get("burdenFactor"), 1.3, 1.0, 3.0)

    add_payroll = new_hires * base_salary * burden_factor
    payroll_after = payroll_now + add_payroll
    ler_now = (gm_month / payroll_now) if payroll_now > 0 else 0.0
    ler_after = (gm_month / payroll_after) if payroll_after > 0 else 0.0
    req_gm_inc = add_payroll * bm["ler"][0]
    req_gm_total = max(0.0, (payroll_after * bm["ler"][0]) - gm_month)
    annual_add_cost_rp = add_payroll * 12.0 * 1e6

    is_no_payroll = payroll_after <= 0
    status, title = "sehat", "Produktivitas SDM Sehat"
    if is_no_payroll:
        status = "waspada" if gm_month > 0 else "kritis"
        title = "Isi Biaya SDM untuk Menghitung LER" if gm_month > 0 else "Data Belum Lengkap (GM & SDM Kosong)"
    elif ler_after < 1.8:
        status, title = "kritis", "Beban Gaji Menggerus Margin"
    elif ler_after < bm["ler"][0]:
        status, title = "waspada", "Waspada: LER di Bawah Target Industri"

    return {
        "module": "ler",
        "industry": resolved_ind,
        "status": status,
        "title": title,
        "metrics": {
            "lerNow": round(ler_now, 2),
            "lerAfter": round(ler_after, 2),
            "addPayrollMonthRp": round(add_payroll * 1e6, 2),
            "annualAddCostRp": round(annual_add_cost_rp, 2),
            "reqGmIncrementalMonthRp": round(req_gm_inc * 1e6, 2),
            "reqGmTotalGapMonthRp": round(req_gm_total * 1e6, 2),
        },
        "benchmark": {"industryLabel": bm["label"], "lerRange": bm["ler"]},
        "escalation": "Financial Decision Canvas" if status != "sehat" else None,
    }


def compute_dscr(d: Dict[str, Any], industry: str = "consumer") -> Dict[str, Any]:
    if not isinstance(d, dict):
        raise ValueError("Input for module 'dscr' must be a JSON object")
    resolved_ind, bm = _resolve_benchmark(industry)
    ebitda_month = _num(d.get("ebitdaMonth"), 0.0, -1e8)
    old_debt_month = _num(d.get("oldDebtMonth"), 0.0, 0.0)
    new_loan = _num(d.get("newLoan"), 0.0, 0.0)
    rate_pct = _num(d.get("ratePct"), 0.0, 0.0, 100.0)
    tenor_months = max(1, int(round(_num(d.get("tenorMonths"), 12.0, 1.0, 360.0))))

    r = (rate_pct / 100.0) / 12.0
    n = tenor_months
    if r > 0:
        factor = (r * math.pow(1.0 + r, n)) / (math.pow(1.0 + r, n) - 1.0)
        new_installment = new_loan * factor
    else:
        new_installment = new_loan / n
    total_debt_month = old_debt_month + new_installment
    is_debt_free = total_debt_month <= 0
    dscr = math.inf if is_debt_free else (ebitda_month / total_debt_month)
    dscr_stress = math.inf if is_debt_free else ((ebitda_month * 0.75) / total_debt_month)
    max_installment_safe = max(0.0, (ebitda_month / bm["dscr"]) - old_debt_month)
    max_safe_loan = (
        max_installment_safe * ((math.pow(1.0 + r, n) - 1.0) / (r * math.pow(1.0 + r, n)))
        if r > 0 else max_installment_safe * n
    )

    status = "sehat"
    title = "Bebas Utang (Tidak Ada Kewajiban Cicilan)" if is_debt_free else "Kapasitas Cicilan Aman"
    if not is_debt_free:
        if dscr < 1.15:
            status, title = "kritis", "Risiko Gagal Bayar / Over-Leverage"
        elif dscr < bm["dscr"] or dscr_stress < 1.0:
            status, title = "waspada", "Cicilan Ketat Saat Omzet Melambat"
    elif ebitda_month <= 0:
        status, title = "waspada", "Bebas Utang, tetapi EBITDA Belum Positif"

    return {
        "module": "dscr",
        "industry": resolved_ind,
        "status": status,
        "title": title,
        "metrics": {
            "isDebtFree": is_debt_free,
            "dscr": _safe_round(dscr, 2),
            "dscrStressMinus25Pct": _safe_round(dscr_stress, 2),
            "newInstallmentMonthRp": round(new_installment * 1e6, 2),
            "totalDebtMonthRp": round(total_debt_month * 1e6, 2),
            "maxSafeLoanRp": round(max_safe_loan * 1e6, 2),
        },
        "benchmark": {"industryLabel": bm["label"], "minDscr": bm["dscr"]},
        "escalation": "Financial Review Canvas" if status != "sehat" else None,
    }


def compute_payback(d: Dict[str, Any], industry: str = "consumer") -> Dict[str, Any]:
    if not isinstance(d, dict):
        raise ValueError("Input for module 'payback' must be a JSON object")
    resolved_ind, _ = _resolve_benchmark(industry)
    capex = _num(d.get("capex"), 0.0, 0.0)
    add_fixed_month = _num(d.get("addFixedMonth"), 0.0, 0.0)
    cm_pct = _num(d.get("cmPct"), 0.0, 0.0, 100.0)
    base_rev_month = _num(d.get("baseRevMonth"), 0.0, 0.0)

    cm_rate = cm_pct / 100.0
    bep_rev = (add_fixed_month / cm_rate) if cm_rate > 0 else (0.0 if add_fixed_month == 0 else math.inf)
    net_base = (base_rev_month * cm_rate) - add_fixed_month
    net_bear = (base_rev_month * 0.7 * cm_rate) - add_fixed_month
    net_bull = (base_rev_month * 1.2 * cm_rate) - add_fixed_month
    pb_base = (capex / net_base) if net_base > 0 else math.inf
    pb_bear = (capex / net_bear) if net_bear > 0 else math.inf
    pb_bull = (capex / net_bull) if net_bull > 0 else math.inf

    status, title = "sehat", "Ekspansi Layak & Payback Cepat"
    if not math.isfinite(pb_base) or pb_base > 30 or not math.isfinite(pb_bear):
        status, title = "kritis", "Risiko Tinggi: Balik Modal Terlalu Lama"
    elif pb_base > 18 or pb_bear > 36:
        status, title = "waspada", "Waspada: Sensitif Terhadap Target Omzet"

    return {
        "module": "payback",
        "industry": resolved_ind,
        "status": status,
        "title": title,
        "metrics": {
            "bepRevMonthRp": _safe_round(bep_rev * 1e6, 2) if math.isfinite(bep_rev) else None,
            "netCashBullMonthRp": round(net_bull * 1e6, 2),
            "netCashBaseMonthRp": round(net_base * 1e6, 2),
            "netCashBearMonthRp": round(net_bear * 1e6, 2),
            "paybackBullMonths": _safe_round(pb_bull, 2),
            "paybackBaseMonths": _safe_round(pb_base, 2),
            "paybackBearMonths": _safe_round(pb_bear, 2),
        },
        "benchmark": {"targetBaseMaxMonths": 18, "bearMustBePositive": True},
        "escalation": "Financial Decision Canvas" if status != "sehat" else None,
    }


def compute_runway(d: Dict[str, Any], industry: str = "consumer") -> Dict[str, Any]:
    if not isinstance(d, dict):
        raise ValueError("Input for module 'runway' must be a JSON object")
    resolved_ind, _ = _resolve_benchmark(industry)
    cash = _num(d.get("cash"), 0.0, 0.0)
    rev_month = _num(d.get("revMonth"), 0.0, 0.0)
    gm_pct = _num(d.get("gmPct"), 0.0, 0.0, 100.0)
    fixed_opex = _num(d.get("fixedOpex"), 0.0, 0.0)
    drop_pct = _num(d.get("dropPct"), 0.0, 0.0, 100.0)

    gm_rate = gm_pct / 100.0
    net_normal = (rev_month * gm_rate) - fixed_opex
    rev_crisis = rev_month * (1.0 - drop_pct / 100.0)
    net_crisis = (rev_crisis * gm_rate) - fixed_opex
    burn_crisis = abs(net_crisis) if net_crisis < 0 else 0.0
    runway_months = (cash / burn_crisis) if burn_crisis > 0 else math.inf
    no_cash_no_opex = cash <= 0 and burn_crisis <= 0 and fixed_opex <= 0
    zero_cash_surplus = cash <= 0 and burn_crisis <= 0 and fixed_opex > 0

    status, title = "sehat", "Cadangan Kas Tangguh"
    if no_cash_no_opex:
        status, title = "waspada", "Data Belum Lengkap / Tanpa Cadangan Kas"
    elif zero_cash_surplus:
        status, title = "waspada", "Surplus Saat Stress, tetapi Cadangan Kas Rp0"
    elif math.isfinite(runway_months) and runway_months < 4:
        status, title = "kritis", "Darurat Kas: Runway Kurang dari 4 Bulan"
    elif math.isfinite(runway_months) and runway_months < 9:
        status, title = "waspada", "Waspada: Perlu Rencana Efisiensi Cadangan"

    return {
        "module": "runway",
        "industry": resolved_ind,
        "status": status,
        "title": title,
        "metrics": {
            "runwayMonths": _safe_round(runway_months, 2) if not no_cash_no_opex else 0.0,
            "isSurplusUnderStress": (not no_cash_no_opex) and (not math.isfinite(runway_months)),
            "netNormalMonthRp": round(net_normal * 1e6, 2),
            "revCrisisMonthRp": round(rev_crisis * 1e6, 2),
            "burnCrisisMonthRp": round(burn_crisis * 1e6, 2),
            "minOpexCutMonthRp": round(burn_crisis * 1e6, 2),
        },
        "benchmark": {"targetRunwayMonthsRange": [6, 9]},
        "escalation": "Financial Review Canvas" if status != "sehat" else None,
    }


DISPATCH = {
    "pricing": compute_pricing,
    "ccc": compute_ccc,
    "ler": compute_ler,
    "dscr": compute_dscr,
    "payback": compute_payback,
    "runway": compute_runway,
}


def compute_module(mod: str, d: Dict[str, Any], industry: str = "consumer") -> Dict[str, Any]:
    if mod not in DISPATCH:
        raise ValueError(f"Unknown module: {mod}")
    return DISPATCH[mod](d, industry=industry)


def mask_result(res: Dict[str, Any]) -> Dict[str, Any]:
    """Strip all Rupiah nominal keys (*Rp) for zero-Rupiah privacy mode."""
    masked_metrics = {k: v for k, v in res["metrics"].items() if not k.endswith("Rp")}
    return {
        "masked": True,
        "module": res["module"],
        "industry": res["industry"],
        "status": res["status"],
        "title": res["title"],
        "ratioMetrics": masked_metrics,
        "benchmark": res["benchmark"],
        "escalation": res["escalation"],
    }


def extract_cash_parser_handoff(payload: Any, drop_pct: float = 30.0) -> Dict[str, Any]:
    """Accept either full binova-cash-parser JSON output or direct financeCalculatorBaseline object."""
    if not isinstance(payload, dict):
        raise ValueError("Invalid binova-cash-parser handoff JSON: expected a JSON object")

    base: Any = None
    analytics = payload.get("analytics")
    if isinstance(analytics, dict) and "financeCalculatorBaseline" in analytics:
        base = analytics.get("financeCalculatorBaseline")
    elif "financeCalculatorBaseline" in payload:
        base = payload.get("financeCalculatorBaseline")
    else:
        base = payload

    if not isinstance(base, dict) or "cashMillion" not in base:
        raise ValueError("Invalid binova-cash-parser handoff JSON: missing financeCalculatorBaseline / cashMillion")

    raw_cash = _num(base.get("cashMillion"), 0.0, None)
    is_overdraft = raw_cash < 0.0
    out: Dict[str, Any] = {
        "runway": {
            "cash": max(0.0, raw_cash),
            "revMonth": _num(base.get("revMonthMillion"), 0.0, 0.0),
            "gmPct": _num(base.get("gmPct"), 30.0, 0.0, 100.0),
            "fixedOpex": _num(base.get("fixedOpexMillion"), 0.0, 0.0),
            "dropPct": _num(drop_pct, 30.0, 0.0, 100.0),
        },
        "dscrHint": {
            "oldDebtMonth": _num(base.get("oldDebtMonthMillion"), 0.0, 0.0),
        },
        "isOverdraft": is_overdraft,
    }
    if is_overdraft:
        out["warnings"] = ["Negative closing balance (overdraft) clamped to 0 for runway calculation"]
    return out


def _read_json_source(src: str) -> Any:
    raw_txt = sys.stdin.read() if src == "-" else Path(src).read_text(encoding="utf-8")
    if not raw_txt.strip():
        raise ValueError("Input JSON source is empty")
    return json.loads(raw_txt)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Binova Finance Calculator CLI (Zero-Dependency 6-Module CFO Engine)")
    parser.add_argument("--module", choices=VALID_MODULES, help="Run a single calculator module")
    parser.add_argument("--all", action="store_true", help="Run all 6 modules for a preset or JSON input")
    parser.add_argument("--preset", choices=tuple(PRESETS.keys()), default="nayz", help="Built-in Indonesian company preset")
    parser.add_argument("--industry", choices=tuple(BENCHMARKS.keys()), help="Override industry benchmark")
    parser.add_argument("--input-json", help="Path to JSON file with module parameters (or '-' for stdin)")
    parser.add_argument("--from-cash-parser", help="Path to JSON output from binova-cash-parser (or '-' for stdin)")
    parser.add_argument("--drop-pct", type=float, default=30.0, help="Revenue drop %% (0 to 100, default 30.0) for --from-cash-parser")
    parser.add_argument("--mask", action="store_true", help="Strip all Rupiah figures and output ratios/verdicts only")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON output")
    args = parser.parse_args(argv)

    try:
        if not math.isfinite(args.drop_pct) or args.drop_pct < 0.0 or args.drop_pct > 100.0:
            raise ValueError("--drop-pct must be a finite number between 0 and 100")

        preset_obj = PRESETS[args.preset]
        industry = args.industry or preset_obj["industry"]

        if args.from_cash_parser:
            payload = _read_json_source(args.from_cash_parser)
            handoff = extract_cash_parser_handoff(payload, drop_pct=args.drop_pct)
            res = compute_runway(handoff["runway"], industry=industry)
            out: Any = mask_result(res) if args.mask else {"handoff": handoff, "runwayAudit": res}
            print(json.dumps(out, indent=2 if args.pretty else None, ensure_ascii=False, allow_nan=False))
            return 0

        custom_data: Optional[Dict[str, Any]] = None
        if args.input_json:
            parsed = _read_json_source(args.input_json)
            if not isinstance(parsed, dict):
                raise ValueError("--input-json must contain a JSON object")
            custom_data = parsed

        if args.all or not args.module:
            results = {}
            for mod in VALID_MODULES:
                if custom_data is not None and mod in custom_data:
                    mod_input = custom_data[mod]
                    if not isinstance(mod_input, dict):
                        raise ValueError(f"Module '{mod}' in --input-json must be a JSON object")
                else:
                    mod_input = preset_obj["data"][mod]
                r = compute_module(mod, mod_input, industry=industry)
                results[mod] = mask_result(r) if args.mask else r
            out = {"preset": args.preset, "industry": industry, "results": results}
        else:
            if custom_data is not None:
                nested = custom_data.get(args.module)
                if args.module in custom_data:
                    if not isinstance(nested, dict):
                        raise ValueError(f"Module '{args.module}' in --input-json must be a JSON object")
                    mod_input = nested
                else:
                    mod_input = custom_data
            else:
                mod_input = preset_obj["data"][args.module]
            r = compute_module(args.module, mod_input, industry=industry)
            out = mask_result(r) if args.mask else r

        print(json.dumps(out, indent=2 if args.pretty else None, ensure_ascii=False, allow_nan=False))
        return 0
    except (OSError, json.JSONDecodeError, ValueError, TypeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
