# 04 — The Wealth Statement (Section 116) and Reconciliation

> The wealth statement is **mandatory** for a resident individual filing a return, and its **reconciliation is the #1 reason IRIS refuses to submit**. This file explains every component and exactly how to make it balance. Pair it with the `reconcile` command of the bundled `pk_tax.py` script to check the math before touching IRIS.

## Table of contents
- [Why it exists and why it's mandatory](#why)
- [What it contains](#contents)
- [The reconciliation identity (the core rule)](#identity)
- [Building each side: assets and liabilities](#assets-liabilities)
- [Personal expenses](#expenses)
- [Inflows and outflows that aren't "income" or "expense"](#inflows-outflows)
- [First-time filer: the opening-position problem](#opening)
- [Worked example](#example)
- [Common reconciliation failures and how to fix them](#failures)

---

## Why it exists and why it's mandatory <a name="why"></a>

Section 116 of the Income Tax Ordinance 2001 requires a **resident individual** filing a return to also file a **Wealth Statement** plus a **Wealth Reconciliation Statement**. Its purpose is to make sure your **lifestyle and asset growth are consistent with your declared income**. If your net worth grew by far more than (income − expenses), FBR wants to know where the extra came from — otherwise the difference looks like undeclared income.

FBR enforces this mechanically: the wealth statement **will only submit** once the change in your net assets equals (income − expenses). If it doesn't reconcile, **you cannot submit the return at all**. So the wealth statement isn't optional paperwork — it's a gate on the whole filing.

---

## What it contains <a name="contents"></a>

Three logical parts:

1. **Assets** — everything you own, **valued at cost** (not market value), as at **30 June** of the tax year. (Cost basis is important — see failures below.)
2. **Liabilities** — everything you owe as at 30 June (loans, credit balances, mortgages).
3. **Reconciliation of Net Assets** — the worksheet that ties the change in (assets − liabilities) to (income − expenses + other inflows − other outflows).

**Net assets = total assets − total liabilities.** The statement is filed for the **closing** date (30 June of the tax year) and references the **opening** date (30 June of the prior year, i.e., the previous year's closing net assets).

---

## The reconciliation identity (the core rule) <a name="identity"></a>

This is the equation IRIS checks. Everything else is bookkeeping in service of making it true:

```
Opening net assets (30 June, prior year)
  + Total income for the year        (taxable income + exempt income + any income not chargeable)
  + Inflows                          (gifts received, loans received, inheritance, foreign remittance received, asset disposal proceeds, etc.)
  − Personal expenses                (everything you spent on living)
  − Outflows                         (gifts given, loans given/repaid, etc.)
  = Closing net assets (30 June, this year)
```

Equivalently, the **gap that must be zero** is:

```
Closing net assets − Opening net assets − (Income + Inflows − Expenses − Outflows) = 0
```

If that gap is **positive**, your assets grew **more** than your declared sources explain → you're under-declaring income, under-stating an inflow, or over-stating expenses, OR (most commonly) you simply **forgot to record an inflow** (like a remittance, gift, or the year's salary in full) or **understated expenses**.
If the gap is **negative**, your declared income/inflows **exceed** your asset growth + expenses → you've likely **understated assets/expenses** or **double-counted income**.

> Use the bundled script: `python pk_tax.py reconcile ...` computes this gap for you and tells you which direction you're off, before you fight with IRIS.

---

## Building each side: assets and liabilities <a name="assets-liabilities"></a>

**Asset categories IRIS provides (typical):**
- **Property** (land, house, plots, shops) — at cost.
- **Vehicles** — at cost.
- **Bank balances** — closing balances across all accounts as at 30 June.
- **Cash in hand** — be realistic; large unexplained cash is a flag.
- **Investments** — shares, mutual funds, bonds, prize bonds, **business capital**, foreign assets.
- **Receivables / advances / loans given to others.**
- **Insurance / pension** accumulations where applicable.
- **Household effects, jewellery, etc.** (often declared as a reasonable lump value at cost).

**Liability categories:**
- **Loans** (bank, personal, mortgage) outstanding as at 30 June.
- **Credit balances / payables.**

**Valuation rule:** record assets at **historical cost** (what you paid), not current market value. Revaluing assets to market each year is a classic mistake that breaks reconciliation, because the "gain" isn't income you earned and so has nothing to offset it.

---

## Personal expenses <a name="expenses"></a>

IRIS has a **Personal Expenses** schedule. You must enter what you actually spent living during the year. Typical lines:
- Rent (if renting) / property running costs
- Utilities (electricity, gas, water, phone, internet)
- Vehicle running and maintenance / fuel
- Travel
- Education / children's fees
- Medical
- Household / general living
- Functions, donations, gifts (gifts given may also be an outflow)
- Taxes paid / profit on loans paid

**Why people get this wrong:** they understate expenses to look frugal, but that *breaks* the reconciliation — if you earned X, spent very little, but your bank balance only rose a bit, the unspent money has to be *somewhere* (cash, another asset). Declared expenses must be realistic enough that **income − expenses** matches your actual **asset growth**. Don't game it; reconcile it.

---

## Inflows and outflows that aren't "income" or "expense" <a name="inflows-outflows"></a>

These are the items people forget, and they're the usual cause of a stubborn imbalance:

**Inflows (increase assets without being taxable salary):**
- **Foreign remittances received** through banking channels (keep the encashment/credit certificate; see the Section 111(4) shield in `05-foreign-salary-classification.md`).
- **Gifts received** (declare giver and relationship; gifts from immediate relatives via banking channel are generally fine).
- **Inheritance.**
- **Loans received.**
- **Proceeds from selling an asset** (the cash from a sold car/property).
- **Maturity of investments / prize bond winnings** (winnings are also income subject to WHT).

**Outflows (decrease assets without being a living expense):**
- **Gifts given** to others.
- **Loans given** to others, or **loan principal repaid**.
- **Asset purchases** are *not* outflows in the reconciliation sense — they're a **reallocation** (cash down, asset up), so net assets are unchanged by a purchase itself.

Getting these in is usually what closes a gap. The `reconcile` script lets you pass inflows and outflows as lists so you can see the effect.

---

## First-time filer: the opening-position problem <a name="opening"></a>

A first-time filer has **no prior-year wealth statement on record**, so there's no system-stored opening figure. You must **establish the opening net assets** (as at 30 June of the prior year) yourself, honestly reconstructed from what you owned and owed on that date. Practical guidance:

- Reconstruct opening assets at **cost** as best you can (bank balances on that date are easy from statements; property/vehicle at purchase cost; reasonable household/jewellery value).
- The opening figure becomes the anchor for the identity. If you set a sensible opening position, the year's (income − expenses ± inflows/outflows) should bridge to your closing position.
- Keep your working (a simple spreadsheet) in case of query — FBR can ask how you arrived at opening wealth.

> A clean, defensible **opening statement** in year one saves years of reconciliation pain, because every future year just builds on it.

---

## Worked example <a name="example"></a>

Salaried remote worker, Tax Year 2025 (illustrative, round numbers):

- Opening net assets (30 Jun 2024): **Rs. 3,000,000** (bank Rs. 1.5M, car at cost Rs. 1.2M, household Rs. 0.3M).
- Salary income for the year: **Rs. 6,000,000** (all PKR-credited).
- Personal expenses for the year: **Rs. 2,400,000**.
- Inflows: a **Rs. 500,000** gift from father (banking channel).
- Outflows: none.
- Closing net assets (30 Jun 2025) should be: 3,000,000 + 6,000,000 + 500,000 − 2,400,000 − 0 = **Rs. 7,100,000**.

So the closing wealth statement must total **Rs. 7,100,000** in net assets (e.g., bank Rs. 5.6M, car Rs. 1.2M, household Rs. 0.3M). If the user's actual declared closing assets come to, say, Rs. 6,600,000, there's a **Rs. 500,000 gap** — which is exactly the gift they forgot to record as an inflow. Add it and it reconciles.

Run it through the script:
```
python pk_tax.py reconcile \
  --opening 3000000 --income 6000000 --expenses 2400000 \
  --inflows 500000 --closing 7100000
# -> Reconciled: gap = 0
```

---

## Common reconciliation failures and how to fix them <a name="failures"></a>

| Symptom | Likely cause | Fix |
|---------|-------------|-----|
| Assets grew more than income explains (positive gap) | Forgot an **inflow** (remittance, gift, loan received, asset-sale proceeds), or **understated expenses**, or under-declared income | Add the missing inflow; make expenses realistic; confirm full-year salary captured |
| Income exceeds asset growth + expenses (negative gap) | **Understated assets/closing balances**, **double-counted income**, or **overstated expenses** | Reconcile closing bank balances to statements; remove double counts |
| Gap exactly equals a known number | A single forgotten item of that amount | Find the gift/loan/transfer of that size and record it |
| Reconciles this year but FBR queries it | **Market-valued** an asset instead of cost; revaluation created a phantom gain | Restate assets at **cost** |
| Can't establish opening position | First-time filer with no prior statement | Reconstruct opening net assets at cost from records (see above) |
| Cash-in-hand implausibly large | Used cash as a plug to force a balance | Don't plug with cash; find the real inflow/expense that's off |

The golden rule: **don't force the balance with a fake cash figure.** Find the real missing inflow, outflow, or expense. A forced balance survives submission but invites audit.
