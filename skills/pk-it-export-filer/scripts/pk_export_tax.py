#!/usr/bin/env python3
"""
pk_export_tax.py — s154A IT/software-export + salary tax helper for the
pk-it-export-filer skill.

This is the export-specific companion to the generic pk-tax-filer calculator
(see ../../pk-tax-filer/scripts/pk_tax.py). It models the two-stream computation
that a Pakistani RESIDENT INDIVIDUAL faces when the same return mixes:

  - LOCAL SALARY            -> NORMAL slab tax (NTR), "Income from Salary".
  - FOREIGN IT/ITeS/software EXPORT proceeds -> SECTION 154A FINAL tax
                              (1% if NOT PSEB-registered, 0.25% if PSEB-registered).

These two streams live in ONE return but are NEVER mixed in the computation:
export income is excluded from normal taxable income, so slab tax is charged on
SALARY ONLY, and the s154A final tax is charged separately on the GROSS export
proceeds. IRIS nets the whole thing (salary slab tax + s154A final tax - all
withholding) into a single payable/refund line.

Subcommands:

  calc       Compute salary slab tax (NTR on salary only), the s154A final tax
             (1% or 0.25% on gross export proceeds), total tax chargeable, total
             withholding, and the net REFUND / PAYABLE. Flags the export-WHT
             shortfall (banks often don't withhold 154A on inflows that arrive
             as plain/home remittances) and shows how it nets against salary
             over-withholding.

  reconcile  Check the Wealth Statement reconciliation identity that IRIS
             enforces (the UNRECONCILED AMOUNT must be 0 or IRIS blocks submit):
                 opening + income + inflows - tax - expenses - outflows == closing
             Reports the gap and which direction it's off. Note: unlike a pure
             salaried filer, INCOME TAX PAID is modelled here as an explicit
             OUTFLOW (in IRIS it goes under "Adjustments in Outflows", code 7098),
             so it is a separate --tax input. Income is the GROSS of BOTH streams
             (salary + gross export proceeds), since the final-tax export income
             must be entered in the reconciliation Inflows too (often NOT
             auto-filled by IRIS).

  years      List supported tax years and their slab/surcharge parameters.

The slab tables are data-driven (see TAX_YEARS), carried from pk_tax.py, so a new
Finance Act is added by appending a year entry — no logic changes needed.

IMPORTANT — VERIFY EVERYTHING FOR THE FILING YEAR:
  * Slabs, the high-earner surcharge rate/threshold, the s154A rate (1% / 0.25%),
    and the PSEB 0.25% sunset (extended to ~30-Jun-2029 per Budget 2026-27) all
    drift between Finance Acts. Confirm the current FBR notification for your tax
    year before relying on a number. See references/06-adjustable-tax-credits.md,
    references/02-income-classification-154a.md, and assets/wealth-statement-worksheet.md.
  * This is a PREPARATION aid, not formal tax/legal advice. Get an advisor to
    sign off the classification call, soft gift/opening-wealth figures, and any
    large-refund return.

Usage examples:
  python pk_export_tax.py calc --year 2025 --salary 2000000 --export 2400000 \
      --salary-wht 250000 --export-wht 12000
  python pk_export_tax.py calc --year 2026 --salary 2000000 --export 2400000 \
      --pseb --salary-wht 250000 --export-wht 6000 --other-wht 8000
  python pk_export_tax.py reconcile --opening 3000000 --income 4400000 \
      --tax 262000 --expenses 1500000 --closing 5638000
  python pk_export_tax.py reconcile --opening 3000000 --income 4400000 \
      --tax 262000 --expenses 1500000 --inflows 200000 --gifts 100000 \
      --closing 5738000
  python pk_export_tax.py years
"""

import argparse
import sys

# ---------------------------------------------------------------------------
# Salaried-individual slab data, carried from pk-tax-filer/scripts/pk_tax.py.
# Each tax year defines:
#   - "slabs": list of (lower_bound_inclusive, fixed_amount, marginal_rate)
#       applied to the portion of income above lower_bound. Bounds ascend.
#   - "surcharge_rate": fraction of computed income tax added when taxable
#       income exceeds "surcharge_threshold".
#   - "surcharge_threshold": income above which the surcharge applies.
#   - "label": human description of the source Finance Act.
#
# TY2025 = Finance Act 2024 (income 1 Jul 2024 - 30 Jun 2025).
# TY2026 = Finance Act 2025 (income 1 Jul 2025 - 30 Jun 2026).
#
# VERIFY these against the current Finance Act / FBR notification for the year
# you are filing — salaried slabs and the surcharge have changed most years.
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

# s154A export-of-services FINAL-tax rates. VERIFY for the filing year.
#   1.00%  -> NOT PSEB-registered.
#   0.25%  -> PSEB-registered (concessional final rate; per Budget 2026-27 the
#             0.25% FTR was extended to ~30-Jun-2029 — re-confirm the sunset).
EXPORT_RATE_NON_PSEB = 0.0100
EXPORT_RATE_PSEB = 0.0025


def fmt(amount):
    """Format a number as PKR with thousands separators and no false precision."""
    return "PKR {:,.0f}".format(round(amount))


def compute_slab_tax(year, taxable_income):
    """Return slab tax (before surcharge) for taxable_income in the given year.

    Only SALARY (normal-tax income) is passed here; s154A export income is NOT
    part of taxable_income — it is taxed separately as final tax.
    """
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
    """Return (surcharge_amount, applied_bool). Surcharge keys off SALARY only."""
    cfg = TAX_YEARS[year]
    if taxable_income > cfg["surcharge_threshold"]:
        return slab_tax * cfg["surcharge_rate"], True
    return 0.0, False


def cmd_calc(args):
    year = args.year
    salary = args.salary
    export = args.export
    pseb = args.pseb
    salary_wht = args.salary_wht or 0.0
    export_wht = args.export_wht or 0.0
    other_wht = args.other_wht or 0.0

    if export < 0:
        print("Error: export proceeds cannot be negative.", file=sys.stderr)
        return 2

    try:
        slab_tax = compute_slab_tax(year, salary)
    except ValueError as e:
        print("Error: {}".format(e), file=sys.stderr)
        return 2

    surcharge, applied = compute_surcharge(year, salary, slab_tax)
    salary_tax = slab_tax + surcharge

    # s154A final tax on GROSS export proceeds (NOT netted into slab tax).
    export_rate = EXPORT_RATE_PSEB if pseb else EXPORT_RATE_NON_PSEB
    export_tax = export * export_rate

    total_chargeable = salary_tax + export_tax
    total_wht = salary_wht + export_wht + other_wht
    payable = total_chargeable - total_wht  # >0 payable, <0 refundable

    # Export-side self-balance view: did the bank(s) actually withhold the full
    # 1% / 0.25%? A shortfall is normal when an inflow arrived as a plain/home
    # remittance (not purpose-coded as IT export) so no 154A was deducted.
    export_shortfall = export_tax - export_wht

    cfg = TAX_YEARS[year]
    rate_label = "0.25% (PSEB-registered)" if pseb else "1% (not PSEB-registered)"

    print("=" * 64)
    print(cfg["label"])
    print("=" * 64)
    print("STREAM 1 — Local salary  (NORMAL slab tax / NTR)")
    print("  Taxable salary:                  {}".format(fmt(salary)))
    print("  Slab tax:                        {}".format(fmt(slab_tax)))
    if applied:
        pct = int(round(cfg["surcharge_rate"] * 100))
        print("  Surcharge ({}%, salary > {}): {}".format(
            pct, fmt(cfg["surcharge_threshold"]), fmt(surcharge)))
    else:
        print("  Surcharge:                       PKR 0  (salary at/under {})".format(
            fmt(cfg["surcharge_threshold"])))
    print("  Salary tax (NTR):                {}".format(fmt(salary_tax)))
    print("-" * 64)
    print("STREAM 2 — IT/ITeS/software export  (s154A FINAL tax)")
    print("  Gross export proceeds received:  {}".format(fmt(export)))
    print("  s154A rate:                      {}".format(rate_label))
    print("  s154A final tax:                 {}".format(fmt(export_tax)))
    print("-" * 64)
    print("TOTAL tax chargeable:              {}".format(fmt(total_chargeable)))
    print("Withholding — salary u/s 149:      {}".format(fmt(salary_wht)))
    print("Withholding — export u/s 154A:     {}".format(fmt(export_wht)))
    print("Withholding — other (236/234/...): {}".format(fmt(other_wht)))
    print("TOTAL withholding (credits):       {}".format(fmt(total_wht)))
    print("=" * 64)
    if payable > 0:
        print("NET TAX PAYABLE:                   {}".format(fmt(payable)))
    elif payable < 0:
        print("NET REFUNDABLE / excess paid:      {}".format(fmt(-payable)))
    else:
        print("NET POSITION:                      PKR 0 (balances exactly)")
    print("=" * 64)
    print()

    # Export-line commentary — the central s154A gotcha.
    print("Export line (s154A self-balance view):")
    print("  s154A tax due on gross proceeds: {}".format(fmt(export_tax)))
    print("  s154A actually withheld by bank: {}".format(fmt(export_wht)))
    if export_shortfall > 1.0:
        print("  -> SHORTFALL of {} on the export line.".format(fmt(export_shortfall)))
        print("     This is normal: banks often DON'T deduct 154A when an inflow")
        print("     is not purpose-coded as IT export (it lands as a plain/home")
        print("     remittance). The CPR ledger only shows withheld receipts, so")
        print("     the claimable export credit is less than the full rate.")
        print("     INCOME = GROSS proceeds received (all foreign receipts from")
        print("     bank statements), NOT just the receipts a bank withheld on.")
        if payable < 0:
            print("     The shortfall typically NETS against the over-withheld salary")
            print("     above — the whole return still resolves to a REFUND, and IRIS")
            print("     nets the computation, so no separate payment is needed.")
        else:
            print("     Here the shortfall is not fully absorbed by salary over-")
            print("     withholding — a net amount is payable. Pay via PSID, or")
            print("     accept the netted figure IRIS computes on the live form.")
    elif export_shortfall < -1.0:
        print("  -> OVER-withheld on the export line by {}.".format(fmt(-export_shortfall)))
        print("     Confirm the gross export figure is the FULL year's proceeds")
        print("     (banks shouldn't withhold more than the rate on true exports).")
    else:
        print("  -> Export line self-balances (bank withheld the full rate).")
    print()
    print("Reminders:")
    print("  * Salary slab tax is charged on SALARY ONLY — export income is")
    print("    excluded from normal taxable income (entered in the Fixed/Final")
    print("    Tax schedule and the middle 'Final/Fixed Tax' income column).")
    print("  * Leave the 'Option out of PTR' tab BLANK to STAY in the final regime.")
    print("  * Claim export WHT only to the extent on the CPR ledger / certified.")
    print("  * VERIFY slabs, surcharge, and the s154A rate (and PSEB sunset) for")
    print("    your tax year against the current FBR notification.")
    print("  * Preparation aid only — not formal tax/legal advice.")
    return 0


def cmd_reconcile(args):
    opening = args.opening
    income = args.income          # GROSS of BOTH streams (salary + gross export)
    tax = args.tax                # total withholding/income tax paid (an OUTFLOW)
    expenses = args.expenses
    closing = args.closing
    inflows = sum(args.inflows) if args.inflows else 0.0
    outflows = sum(args.outflows) if args.outflows else 0.0
    gifts = sum(args.gifts) if args.gifts else 0.0

    total_outflows = outflows + gifts
    # IRIS identity (income tax paid is an explicit OUTFLOW under 7098):
    #   opening + income + inflows - tax - expenses - outflows == closing
    expected_closing = opening + income + inflows - tax - expenses - total_outflows
    gap = closing - expected_closing

    print("=" * 64)
    print("WEALTH RECONCILIATION CHECK (s116)")
    print("=" * 64)
    print("Opening net assets (prior 30 Jun):    {}".format(fmt(opening)))
    print("+ Total income (salary + GROSS export): {}".format(fmt(income)))
    print("+ Other inflows (remittance/gift recd): {}".format(fmt(inflows)))
    print("- Income tax paid/deducted (outflow):   {}".format(fmt(tax)))
    print("- Personal expenses:                    {}".format(fmt(expenses)))
    print("- Gifts given (named recipient CNIC):   {}".format(fmt(gifts)))
    print("- Other outflows:                       {}".format(fmt(outflows)))
    print("-" * 64)
    print("= Expected closing net assets:          {}".format(fmt(expected_closing)))
    print("  Declared closing net assets:          {}".format(fmt(closing)))
    print("=" * 64)

    tolerance = 1.0  # within 1 rupee = balanced
    if abs(gap) <= tolerance:
        print("RESULT: RECONCILED  (UNRECONCILED AMOUNT = PKR 0)")
        print("IRIS should accept this — the unreconciled field must be 0 to submit.")
        print()
        print("Cross-checks before you submit:")
        print("  * The GROSS export income is entered in Inflows 'Income subject to")
        print("    Final/Fixed Tax' (7033) — IRIS often does NOT auto-fill it.")
        print("  * The income-tax figure here MUST match the return's total claimed")
        print("    withholding. If you change a credit, change it here too.")
        return 0

    print("RESULT: NOT RECONCILED  (UNRECONCILED AMOUNT = {})".format(fmt(gap)))
    print("IRIS will BLOCK submission until this is 0.")
    print()
    if gap > 0:
        print("Declared closing assets EXCEED what your sources explain by")
        print("{}. Assets grew more than (income + inflows - tax - expenses -".format(fmt(gap)))
        print("outflows) accounts for. Likely causes:")
        print("  - A forgotten INFLOW of about {} (foreign remittance, gift or".format(fmt(gap)))
        print("    loan received, asset-sale proceeds).")
        print("  - UNDER-declared GROSS export income (did you include EVERY")
        print("    foreign receipt, including ones the bank didn't withhold on?).")
        print("  - Overstated expenses or tax.")
        print("Fix: add the missing inflow / correct the gross export income.")
    else:
        print("Declared SOURCES exceed your asset growth + expenses + tax by")
        print("{}. Likely causes:".format(fmt(-gap)))
        print("  - UNDERSTATED closing assets / bank balances (add ~{}).".format(fmt(-gap)))
        print("  - An OUTFLOW not recorded (gift given — needs a recipient CNIC;")
        print("    or a loan repaid).")
        print("  - Overstated income, or double-counted an inflow.")
        print("Fix: reconcile closing balances to 30-Jun statements; record outflows.")
    print()
    print("Tips:")
    print("  * Do NOT plug the gap with a fake cash-in-hand figure — find the real")
    print("    missing line. The residual exposure is s111 unexplained assets.")
    print("  * Household money given to a spouse is a PERSONAL EXPENSE, not a gift.")
    print("    A genuine gift needs the recipient's CNIC; avoid one huge gift to a")
    print("    single non-filer (audit flag). Anchor figures to actual transfers.")
    print("  * See assets/wealth-statement-worksheet.md.")
    return 1


def cmd_years(args):
    print("Supported tax years (salary slabs):")
    for y in sorted(TAX_YEARS):
        cfg = TAX_YEARS[y]
        pct = int(round(cfg["surcharge_rate"] * 100))
        print("  {}  - {}  (surcharge {}% over {})".format(
            y, cfg["label"], pct, fmt(cfg["surcharge_threshold"])))
    print()
    print("s154A export-of-services FINAL-tax rates (VERIFY for your year):")
    print("  {:.2%}  - NOT PSEB-registered".format(EXPORT_RATE_NON_PSEB))
    print("  {:.2%}  - PSEB-registered (sunset ~30-Jun-2029 per Budget 2026-27)".format(
        EXPORT_RATE_PSEB))
    print()
    print("To add a new year, append an entry to TAX_YEARS in this script.")
    print("Always confirm slabs/surcharge/rates against the current FBR notification.")
    return 0


def build_parser():
    p = argparse.ArgumentParser(
        description="Pakistan s154A IT-export + salary tax helper "
                    "(calc + wealth reconcile).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    sub = p.add_subparsers(dest="command")

    pc = sub.add_parser(
        "calc",
        help="Compute salary slab tax + s154A export final tax and the net "
             "refund/payable.")
    pc.add_argument("--year", type=int, required=True,
                    help="Tax year (e.g., 2025 or 2026).")
    pc.add_argument("--salary", type=float, required=True,
                    help="Annual taxable LOCAL salary in PKR (normal slab tax).")
    pc.add_argument("--export", type=float, required=True,
                    help="GROSS foreign IT/ITeS/software EXPORT proceeds RECEIVED "
                         "in the year (sum of ALL foreign receipts), PKR.")
    pc.add_argument("--pseb", action="store_true",
                    help="PSEB-registered -> s154A rate 0.25%% (else 1%%).")
    pc.add_argument("--salary-wht", type=float, default=0.0,
                    help="Salary tax withheld u/s 149 (per CPR / certificate), PKR.")
    pc.add_argument("--export-wht", type=float, default=0.0,
                    help="s154A tax withheld by the bank on export proceeds "
                         "(per CPR ledger), PKR.")
    pc.add_argument("--other-wht", type=float, default=0.0,
                    help="Other adjustable withholding (s236 phone/internet/card, "
                         "s234 vehicle, etc.), PKR.")
    pc.set_defaults(func=cmd_calc)

    pr = sub.add_parser(
        "reconcile",
        help="Check the s116 wealth-statement reconciliation identity.")
    pr.add_argument("--opening", type=float, required=True,
                    help="Opening net assets (prior year 30 June), PKR.")
    pr.add_argument("--income", type=float, required=True,
                    help="Total income for the year = salary + GROSS export "
                         "proceeds (both streams), PKR.")
    pr.add_argument("--tax", type=float, required=True,
                    help="Income tax paid/deducted during the year (total "
                         "withholding) — modelled as an OUTFLOW (IRIS 7098), PKR.")
    pr.add_argument("--expenses", type=float, required=True,
                    help="Total personal expenses for the year, PKR.")
    pr.add_argument("--closing", type=float, required=True,
                    help="Declared closing net assets (this year 30 June), PKR.")
    pr.add_argument("--inflows", type=float, nargs="*", default=[],
                    help="Other inflows: gifts/loans RECEIVED, remittances, "
                         "asset-sale proceeds. Space-separated list, PKR.")
    pr.add_argument("--gifts", type=float, nargs="*", default=[],
                    help="Gifts GIVEN this year (each needs a recipient CNIC in "
                         "IRIS). Space-separated list, PKR.")
    pr.add_argument("--outflows", type=float, nargs="*", default=[],
                    help="Other outflows (loans given/repaid). "
                         "Space-separated list, PKR.")
    pr.set_defaults(func=cmd_reconcile)

    py = sub.add_parser("years", help="List supported tax years and parameters.")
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
