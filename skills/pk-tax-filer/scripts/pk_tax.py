#!/usr/bin/env python3
"""
pk_tax.py — Pakistan salaried income-tax helper for the pk-tax-filer skill.

Two subcommands:

  calc       Compute slab tax + high-earner surcharge for a salaried individual
             for a given tax year, and (optionally) net off adjustable withholding
             to show tax payable / refundable.

  reconcile  Check the Wealth Statement reconciliation identity that IRIS enforces:
                 opening + income + inflows - expenses - outflows == closing
             Reports the gap and which direction it's off, so the user can fix it
             BEFORE fighting with the IRIS form.

The slab tables are data-driven (see TAX_YEARS) so new Finance Acts can be added
by appending a new year entry — no logic changes needed.

IMPORTANT: Slabs/surcharge change most years. Always confirm the figures for the
year being filed against the current Finance Act / FBR. See references/06-tax-rates-slabs.md.

Usage examples:
  python pk_tax.py calc --year 2025 --income 6000000
  python pk_tax.py calc --year 2026 --income 12000000 --withholding 80000
  python pk_tax.py reconcile --opening 3000000 --income 6000000 \
      --expenses 2400000 --inflows 500000 --closing 7100000
  python pk_tax.py reconcile --opening 3000000 --income 6000000 \
      --expenses 2400000 --inflows 300000 200000 --outflows 100000 --closing 6900000
  python pk_tax.py years        # list supported tax years
"""

import argparse
import sys

# ---------------------------------------------------------------------------
# Slab data. Each tax year defines:
#   - "slabs": list of (lower_bound_inclusive, fixed_amount, marginal_rate)
#       applied to the portion of income above lower_bound. Bounds must ascend.
#   - "surcharge_rate": fraction of computed income tax added when taxable income
#       exceeds "surcharge_threshold".
#   - "surcharge_threshold": income above which the surcharge applies.
#   - "label": human description of the source Finance Act.
#
# Salaried individual rates.
# TY2025 = Finance Act 2024 (income 1 Jul 2024 - 30 Jun 2025).
# TY2026 = Finance Act 2025 (income 1 Jul 2025 - 30 Jun 2026).
# ---------------------------------------------------------------------------
TAX_YEARS = {
    2025: {
        "label": "Tax Year 2025 (Finance Act 2024)",
        "slabs": [
            (0,         0,       0.00),
            (600000,    0,       0.05),
            (1200000,   30000,   0.15),
            (2200000,   180000,  0.25),
            (3200000,   430000,  0.30),
            (4100000,   700000,  0.35),
        ],
        "surcharge_rate": 0.10,        # 10% for individuals/AOPs
        "surcharge_threshold": 10000000,
    },
    2026: {
        "label": "Tax Year 2026 (Finance Act 2025)",
        "slabs": [
            (0,         0,       0.00),
            (600000,    0,       0.01),
            (1200000,   6000,    0.11),
            (2200000,   116000,  0.23),
            (3200000,   346000,  0.30),
            (4100000,   616000,  0.35),
        ],
        "surcharge_rate": 0.09,        # reduced to 9% for salaried persons
        "surcharge_threshold": 10000000,
    },
}


def fmt(amount):
    """Format a number as PKR with thousands separators and no false precision."""
    return "PKR {:,.0f}".format(round(amount))


def compute_slab_tax(year, taxable_income):
    """Return slab tax (before surcharge) for taxable_income in the given year."""
    if year not in TAX_YEARS:
        raise ValueError(
            "Unsupported tax year {}. Supported: {}".format(
                year, ", ".join(str(y) for y in sorted(TAX_YEARS))
            )
        )
    if taxable_income < 0:
        raise ValueError("Taxable income cannot be negative.")

    slabs = TAX_YEARS[year]["slabs"]
    # Find the highest slab whose lower bound is <= income.
    applicable = slabs[0]
    for lower, fixed, rate in slabs:
        if taxable_income >= lower:
            applicable = (lower, fixed, rate)
        else:
            break
    lower, fixed, rate = applicable
    return fixed + (taxable_income - lower) * rate


def compute_surcharge(year, taxable_income, slab_tax):
    """Return (surcharge_amount, applied_bool)."""
    cfg = TAX_YEARS[year]
    if taxable_income > cfg["surcharge_threshold"]:
        return slab_tax * cfg["surcharge_rate"], True
    return 0.0, False


def cmd_calc(args):
    year = args.year
    income = args.income
    withholding = args.withholding or 0.0

    try:
        slab_tax = compute_slab_tax(year, income)
    except ValueError as e:
        print("Error: {}".format(e), file=sys.stderr)
        return 2

    surcharge, applied = compute_surcharge(year, income, slab_tax)
    gross_tax = slab_tax + surcharge
    payable = gross_tax - withholding

    cfg = TAX_YEARS[year]
    print("=" * 60)
    print(cfg["label"])
    print("=" * 60)
    print("Taxable income (salary):        {}".format(fmt(income)))
    print("Slab tax:                       {}".format(fmt(slab_tax)))
    if applied:
        pct = int(round(cfg["surcharge_rate"] * 100))
        print("Surcharge ({}%, income > {}): {}".format(
            pct, fmt(cfg["surcharge_threshold"]), fmt(surcharge)))
    else:
        print("Surcharge:                      PKR 0  (income at/under {})".format(
            fmt(cfg["surcharge_threshold"])))
    print("-" * 60)
    print("Gross tax liability:            {}".format(fmt(gross_tax)))
    if withholding:
        print("Less adjustable withholding:    {}".format(fmt(withholding)))
        print("-" * 60)
    if payable >= 0:
        print("TAX PAYABLE (pay via PSID):     {}".format(fmt(payable)))
    else:
        print("REFUNDABLE / excess paid:       {}".format(fmt(-payable)))
    print("=" * 60)
    eff = (gross_tax / income * 100) if income > 0 else 0.0
    print("Effective rate on salary:       {:.2f}%".format(eff))
    print()
    print("Note: a foreign employer does not run Pakistani payroll withholding,")
    print("so the full slab tax typically falls due at filing. Budget for it.")
    print("Verify slabs for the year against the current Finance Act / FBR.")
    return 0


def cmd_reconcile(args):
    opening = args.opening
    income = args.income
    expenses = args.expenses
    closing = args.closing
    inflows = sum(args.inflows) if args.inflows else 0.0
    outflows = sum(args.outflows) if args.outflows else 0.0

    expected_closing = opening + income + inflows - expenses - outflows
    gap = closing - expected_closing  # closing - (everything that should bridge to it)

    print("=" * 60)
    print("WEALTH RECONCILIATION CHECK")
    print("=" * 60)
    print("Opening net assets (prior 30 Jun):  {}".format(fmt(opening)))
    print("+ Total income for the year:        {}".format(fmt(income)))
    print("+ Inflows (gifts/loans/remittance): {}".format(fmt(inflows)))
    print("- Personal expenses:                {}".format(fmt(expenses)))
    print("- Outflows (gifts/loans given):     {}".format(fmt(outflows)))
    print("-" * 60)
    print("= Expected closing net assets:      {}".format(fmt(expected_closing)))
    print("  Declared closing net assets:      {}".format(fmt(closing)))
    print("=" * 60)

    tolerance = 1.0  # within 1 rupee = balanced
    if abs(gap) <= tolerance:
        print("RESULT: RECONCILED  (gap = PKR 0)")
        print("IRIS should accept this reconciliation.")
        return 0

    print("RESULT: NOT RECONCILED  (gap = {})".format(fmt(gap)))
    print()
    if gap > 0:
        print("Your DECLARED closing assets exceed what your sources explain by")
        print("{}. Assets grew more than (income + inflows - expenses -".format(fmt(gap)))
        print("outflows) accounts for. Likely causes:")
        print("  - A forgotten INFLOW of about {} (gift / loan received /".format(fmt(gap)))
        print("    foreign remittance / proceeds from selling an asset).")
        print("  - Understated personal expenses (less likely to help here).")
        print("  - Under-declared income.")
        print("Fix: add the missing inflow, or correct income, so the gap closes.")
    else:
        print("Your declared SOURCES exceed your asset growth + expenses by")
        print("{}. Likely causes:".format(fmt(-gap)))
        print("  - Understated closing assets / bank balances (add the missing")
        print("    asset of about {}).".format(fmt(-gap)))
        print("  - Overstated expenses, or double-counted income.")
        print("  - An OUTFLOW you made (gift/loan given) that isn't recorded.")
        print("Fix: reconcile closing balances to statements; record outflows.")
    print()
    print("Tip: do NOT plug the gap with a fake cash-in-hand figure. Find the")
    print("real missing inflow/outflow/expense. See references/04-wealth-statement.md.")
    return 1


def cmd_years(args):
    print("Supported tax years:")
    for y in sorted(TAX_YEARS):
        cfg = TAX_YEARS[y]
        pct = int(round(cfg["surcharge_rate"] * 100))
        print("  {}  - {}  (surcharge {}% over {})".format(
            y, cfg["label"], pct, fmt(cfg["surcharge_threshold"])))
    print()
    print("To add a new year, append an entry to TAX_YEARS in this script.")
    return 0


def build_parser():
    p = argparse.ArgumentParser(
        description="Pakistan salaried income-tax helper (calc + wealth reconcile).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sub = p.add_subparsers(dest="command")

    pc = sub.add_parser("calc", help="Compute slab tax + surcharge for a salaried individual.")
    pc.add_argument("--year", type=int, required=True, help="Tax year (e.g., 2025 or 2026).")
    pc.add_argument("--income", type=float, required=True,
                    help="Annual taxable salary in PKR.")
    pc.add_argument("--withholding", type=float, default=0.0,
                    help="Adjustable withholding already paid (bank/mobile/vehicle), PKR.")
    pc.set_defaults(func=cmd_calc)

    pr = sub.add_parser("reconcile", help="Check the wealth-statement reconciliation identity.")
    pr.add_argument("--opening", type=float, required=True,
                    help="Opening net assets (prior year 30 June), PKR.")
    pr.add_argument("--income", type=float, required=True,
                    help="Total income for the year (taxable + exempt), PKR.")
    pr.add_argument("--expenses", type=float, required=True,
                    help="Total personal expenses for the year, PKR.")
    pr.add_argument("--closing", type=float, required=True,
                    help="Declared closing net assets (this year 30 June), PKR.")
    pr.add_argument("--inflows", type=float, nargs="*", default=[],
                    help="Non-income inflows: gifts/loans received, remittances, "
                         "asset-sale proceeds. Space-separated list, PKR.")
    pr.add_argument("--outflows", type=float, nargs="*", default=[],
                    help="Outflows: gifts/loans given. Space-separated list, PKR.")
    pr.set_defaults(func=cmd_reconcile)

    py = sub.add_parser("years", help="List supported tax years and their parameters.")
    py.set_defaults(func=cmd_years)

    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return 0
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
