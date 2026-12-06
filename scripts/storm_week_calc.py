#!/usr/bin/env python3
"""
Reproducible CLI for the 2026 Answering Service Pricing Index (CC-BY-4.0).
Loads data/pricing-index.json and computes OnCrew V5 monthly cost (including
the automatic next-tier-up bill cap) across 1x baseline, 2x busy week, and
3x storm surge volumes.
"""
import argparse
import json
from pathlib import Path


def oncrew_monthly_cost(minutes: float, plans: list[dict], apply_bill_cap: bool = True) -> dict:
    raw = []
    for p in plans:
        extra = max(0.0, minutes - p["includedUnits"])
        cost = round(p["monthlyPriceUsd"] + extra * (p["overageRateCents"] / 100.0), 2)
        raw.append((p["key"], cost))
    result = {}
    for i, (k, uncapped) in enumerate(raw):
        if apply_bill_cap:
            # Automatic monthly bill cap: never pay more than a higher tier that would have cost less.
            higher_or_same = raw[i:]
            best_k, best_cost = min(higher_or_same, key=lambda x: x[1])
        else:
            best_k, best_cost = k, uncapped
        result[k] = {
            "uncapped_usd": uncapped,
            "billed_usd": best_cost,
            "capped_to": best_k,
        }
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="OnCrew 80-Vendor Pricing Index & Storm-Week Surge CLI")
    parser.add_argument("--minutes", type=float, default=250.0, help="Baseline monthly answered call minutes (default: 250)")
    parser.add_argument("--json-path", type=Path, default=Path(__file__).resolve().parent.parent / "data" / "pricing-index.json")
    args = parser.parse_args()

    data = json.loads(args.json_path.read_text(encoding="utf-8"))
    plans = data["oncrew"]["plans"]
    print(f"Dataset: {data['name']} (updated {data['updatedAt']})")
    print(f"Vendors verified: {data['totalVendorCount']} ({data['publishedCount']} published pricing, {data['quoteOnlyCount']} quote-only)\n")

    for mult, label in [(1, "1x Baseline"), (2, "2x Busy Week / Heatwave"), (3, "3x Storm Surge")]:
        m = args.minutes * mult
        res = oncrew_monthly_cost(m, plans, apply_bill_cap=True)
        print(f"=== {label}: {m:.0f} answered minutes ===")
        for p in plans:
            r = res[p["key"]]
            cap_note = f" (auto-capped to {r['capped_to']} from ${r['uncapped_usd']:.2f})" if r["capped_to"] != p["key"] else ""
            print(f"  {p['name']:8s} (${p['monthlyPriceUsd']}/mo, {p['includedUnits']}m): ${r['billed_usd']:.2f}{cap_note}")
        print()


if __name__ == "__main__":
    main()
