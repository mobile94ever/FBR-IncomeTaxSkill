# 06 — Tax Rates, Slabs, Surcharge, and Computation

> Year-specific numbers for salaried individuals. The bundled `pk_tax.py calc` command implements these tables exactly — prefer running it over doing slab arithmetic by hand. **Always confirm the applicable Finance Act for the year being filed; slabs change most years.**

## Table of contents
- [How to read a slab table](#how-to-read)
- [Tax Year 2025 (Finance Act 2024)](#ty2025)
- [Tax Year 2026 (Finance Act 2025)](#ty2026)
- [The high-earner surcharge](#surcharge)
- [Computation logic end to end](#computation)
- [Why a foreign-salary worker usually owes the full slab tax at filing](#foreign-owes)
- [Worked examples](#examples)

---

## How to read a slab table <a name="how-to-read"></a>

Pakistan's salaried tax is **progressive and marginal**: each slab's rate applies only to the portion of income **within** that band. The tables below are written in the standard FBR cumulative form ("fixed amount + rate on the excess over the band floor"), which already bakes in the marginal calculation.

"**Taxable income**" for a pure salaried person is essentially the **gross annual salary** (there are few deductions in the current regime). Use the gross PKR salary for the year as taxable income unless a specific deduction/credit genuinely applies.

---

## Tax Year 2025 (Finance Act 2024) <a name="ty2025"></a>
*Income earned 1 July 2024 – 30 June 2025. This is the year a first-time filer in mid-2026 files.*

| Annual taxable income (PKR) | Tax |
|---|---|
| 0 – 600,000 | **0%** |
| 600,001 – 1,200,000 | **5%** of the amount exceeding 600,000 |
| 1,200,001 – 2,200,000 | **30,000 + 15%** of the amount exceeding 1,200,000 |
| 2,200,001 – 3,200,000 | **180,000 + 25%** of the amount exceeding 2,200,000 |
| 3,200,001 – 4,100,000 | **430,000 + 30%** of the amount exceeding 3,200,000 |
| Above 4,100,000 | **700,000 + 35%** of the amount exceeding 4,100,000 |

**Surcharge:** **10%** of the income tax where **taxable income exceeds Rs. 10,000,000** (Finance Act 2024, Section 4AB).

---

## Tax Year 2026 (Finance Act 2025) <a name="ty2026"></a>
*Income earned 1 July 2025 – 30 June 2026. Filable after 30 June 2026.*

The Finance Act 2025 **lowered the burden on lower-middle salary bands** (notably the second slab dropped from 5% to **1%**, and the third/fourth band rates eased) and **reduced the surcharge for salaried persons from 10% to 9%**.

| Annual taxable income (PKR) | Tax |
|---|---|
| 0 – 600,000 | **0%** |
| 600,001 – 1,200,000 | **1%** of the amount exceeding 600,000 |
| 1,200,001 – 2,200,000 | **6,000 + 11%** of the amount exceeding 1,200,000 |
| 2,200,001 – 3,200,000 | **116,000 + 23%** of the amount exceeding 2,200,000 |
| 3,200,001 – 4,100,000 | **346,000 + 30%** of the amount exceeding 3,200,000 |
| Above 4,100,000 | **616,000 + 35%** of the amount exceeding 4,100,000 |

**Surcharge:** **9%** of the income tax for **salaried individuals** where **taxable income exceeds Rs. 10,000,000** (Finance Act 2025).

> The 600,000 zero-tax threshold has held across both years. The big structural change TY2025→TY2026 is the much lighter second slab (5% → 1%) and the modest surcharge cut for salaried persons.

---

## The high-earner surcharge <a name="surcharge"></a>

- Applies **only** when **taxable income exceeds Rs. 10,000,000** in the year.
- It is a **percentage of the computed income tax**, not of income: **10%** for TY2025, **9%** (salaried) for TY2026.
- IRIS adds it automatically in the Tax Chargeable computation when the threshold is crossed.
- For most salaried filers below Rs. 10M, the surcharge is **zero** — don't apply it unless the threshold is exceeded.

---

## Computation logic end to end <a name="computation"></a>

```
1. Taxable income  = gross annual salary (PKR)            [+ other taxable heads if any]
2. Slab tax        = apply the year's slab table to taxable income
3. Surcharge       = (taxable income > 10,000,000) ? slab_tax × surcharge_rate : 0
                      surcharge_rate = 10% (TY2025) | 9% salaried (TY2026)
4. Gross tax       = slab_tax + surcharge
5. Less credits    = adjustable withholding already paid (bank/mobile/vehicle/etc.)  [Adjustable Tax tab]
                   + any genuine tax credits/reductions
6. Tax payable     = gross tax − credits
                      if > 0  → generate PSID, pay, attach CPR, then submit
                      if < 0  → refundable (claimable / carried as per rules)
```

The bundled script does steps 2–6:
```
python pk_tax.py calc --year 2025 --income 6000000 --withholding 50000
```

---

## How a salaried refund actually works <a name="refund"></a>

When step 6 above comes out **negative** (a refundable / credit balance — common for a fully-withheld salaried person), that balance is **NOT paid out automatically**. To actually receive it:

1. **Set a Primary bank account + matching IBAN in your OWN name** in the IRIS profile so FBR has somewhere to credit the money.
2. **File a separate refund application:** Refund menu → **'170 (Application for refund of tax paid in excess)'** → select the **Tax Year** → submit. Filing the return alone does not trigger payment.
3. **Apply within 2 years** of the later of filing the return or paying the tax.
4. The balance may instead be **carried forward / adjusted against a future year** (§170(3)) rather than refunded in cash.
5. A **late filer is not entitled to the refund until on the ATL** — get current on the Active Taxpayer List first.

---

## Why a foreign-salary worker usually owes the full slab tax at filing <a name="foreign-owes"></a>

A domestically employed person has tax **withheld monthly by the employer's payroll**, so at filing the balance is often near zero. A **foreign employer does not operate Pakistani payroll withholding** — they pay the salary **gross** into the PKR account. Therefore:

- There is typically **no salary withholding** to credit in the Adjustable Tax tab (only incidental WHT on bank profit, mobile, vehicle, etc.).
- The **entire computed slab tax falls due at filing**, paid via **PSID/CPR** (`08-payments-psid-cpr.md`).

**Tell the user to budget for this.** Three years of unwithheld salary means the first on-time filing produces a real, lump-sum tax bill — and if filing prior years late, each year's tax plus the late-filer position must be handled. This is a frequent shock for remote workers who assumed "no tax was taken, so I owe nothing."

---

## Worked examples <a name="examples"></a>

**Example 1 — Rs. 6,000,000 salary, TY2025, Rs. 50,000 incidental WHT:**
- Slab: 700,000 + 35% × (6,000,000 − 4,100,000) = 700,000 + 35% × 1,900,000 = 700,000 + 665,000 = **1,365,000**.
- Surcharge: income < 10M → **0**.
- Gross tax: **1,365,000**. Less WHT 50,000 → **tax payable ≈ 1,315,000** via PSID.

**Example 2 — Same Rs. 6,000,000 salary, TY2026:**
- Slab: 616,000 + 35% × (6,000,000 − 4,100,000) = 616,000 + 665,000 = **1,281,000**.
- Surcharge: income < 10M → **0**.
- Gross tax: **1,281,000** (lower than TY2025 for the same income, due to the eased bands).

**Example 3 — Rs. 12,000,000 salary, TY2026 (surcharge applies):**
- Slab: 616,000 + 35% × (12,000,000 − 4,100,000) = 616,000 + 35% × 7,900,000 = 616,000 + 2,765,000 = **3,381,000**.
- Surcharge (salaried 9%, income > 10M): 9% × 3,381,000 = **304,290**.
- Gross tax: 3,381,000 + 304,290 = **3,685,290**.

Always re-run with the script for the exact figure and to avoid arithmetic slips:
```
python pk_tax.py calc --year 2026 --income 12000000
```
