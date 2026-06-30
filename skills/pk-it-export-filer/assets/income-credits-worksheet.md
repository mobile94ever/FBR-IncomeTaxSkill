# Income & credits worksheet

Compute everything **off the form first**. Fill this worksheet by hand (or paste it
into a sheet), get every number to balance here, and only *then* type the figures into
FBR IRIS. This avoids the classic mistakes of this case type: mixing the two income
streams, entering *withheld-only* receipts instead of *gross* proceeds, and claiming a
withholding credit that isn't actually on FBR record.

> **Standing caveat:** this is preparation guidance, not formal tax or legal advice.
> For the classification call (employee-salary vs s154A export), a large refund, the
> soft gift/opening-wealth figures, or any notice/back-year, get an advisor's sign-off
> before you submit.
>
> Rates, slabs, the **0.25% PSEB sunset**, field/section CODES and Task numbers
> **drift between tax years and form versions**. Every code below is a convenience next
> to the **stable field LABEL** - trust the label, treat the code as a hint, and confirm
> the current FBR position for *your* tax year. Anything marked **(verify on the live
> form)** must be re-checked.

**How this maps to the rest of the skill**

- Slab tax + the exact computation: run **`scripts/pk_export_tax.py`** (it does Part A,
  Part B and the net position below in one shot - this worksheet is the data-entry
  side of the same numbers).
- Where each figure goes in IRIS: see `05-entering-income-and-final-tax.md`.
- Evidence for each credit, Maloomat/CPR pull: see `06-adjustable-tax-credits.md` and
  `03-documents-and-data-sources.md`.
- Wealth-statement side (the income flows here must match Reconciliation Inflows):
  see `assets/wealth-statement-worksheet.md`.

All amounts in **PKR**. Tax year runs **1 Jul - 30 Jun**; everything is on a **receipt
basis** (only money actually *credited* in the year). Example figures below are
**generic round illustrations**, not anyone's real numbers.

---

## Part A - Salary (normal slab tax)

Source: your employer's **annual salary tax certificate** (s149) for the tax year, and
the matching CPR deposits. Use **gross** salary as the certificate states it.

| Item | Value | Source / note |
|---|---|---|
| Gross salary (Pay, Wages or Other Remuneration) | `__________` | Salary certificate total |
| Taxable salary subject to normal tax | `__________` | Usually = gross (after exempt items, if any) |
| **Slab tax on salary** (compute, don't guess) | `__________` | Run `scripts/pk_export_tax.py` / see slab table in `01`-equivalent (**verify slabs for your TY**) |
| Salary tax **deducted** by employer (s149) | `__________` | From **CPR** deposits, *not* the IRIS pre-fill - see Part C row 1 |

> Illustrative: gross salary **PKR 2,000,000**, slab tax ≈ the slab computation for
> that TY (**verify on the live form**). Do **not** add export proceeds to this figure
> - they never run through the slabs.

**IRIS landing spot (Part A):** Income from Salary > "Pay, Wages or Other Remuneration"
(code 1009 - verify), in the **"Amount Subject to Normal Tax"** column. Total line 1000
auto-sums.

---

## Part B - Export receipts (section 154A final tax)

> **THE #1 GOTCHA OF THIS FILING.** Your s154A income = **GROSS foreign proceeds
> CREDITED in the year** = the **sum of every foreign receipt** in your bank
> statements - **not** only the receipts a bank withheld 154A on. Banks frequently do
> **not** deduct 154A when an inflow isn't purpose-coded as IT export (it lands as a
> plain "home remittance"). The CPR ledger only shows the *withheld* receipts. List
> **all** receipts here from your statements/PRCs, then reconcile to CPR.

### B.1 Receipts ledger - list every foreign receipt

| # | Date credited | Bank / channel | Purpose code (export vs home-remit) | Gross amount received | 154A WHT deducted (per CPR) | On CPR? (Y/N) |
|---|---|---|---|---|---|---|
| 1 | `________` | `[your bank]` | `________` | `__________` | `__________` | `___` |
| 2 | `________` | `[your bank]` | `________` | `__________` | `__________` | `___` |
| 3 | `________` | `[your bank]` | `________` | `__________` | `__________` | `___` |
| 4 | `________` | `[your bank]` | `________` | `__________` | `__________` | `___` |
| 5 | `________` | `[your bank]` | `________` | `__________` | `__________` | `___` |
| … | `________` | `________` | `________` | `__________` | `__________` | `___` |
| **TOTAL** | | | | **A = `________`** | **W = `________`** | |

- **A = total gross export proceeds** → this is the income figure you enter (twice, by
  design - see below).
- **W = total 154A actually withheld** (sum of CPR-backed deductions) → this is your
  *claimable* final-tax credit.
- Request a **PRC (Proceeds Realization Certificate)** per foreign receipt - it proves
  banking-channel realisation (supports 154A) and reveals each receipt's purpose code.

### B.2 Tax chargeable, credit, and the shortfall

Pick **one** rate. **1%** if **not** PSEB-registered; **0.25%** only if PSEB-registered
**and** the 0.25% regime is still in force for your TY (Budget 2026-27 extended it to
~30-Jun-2029 - **re-verify the current sunset**). PSEB only drops the rate for *future*
receipts, never retroactively.

| Line | Formula | Value |
|---|---|---|
| Gross export proceeds | `A` (from B.1) | `__________` |
| Rate | 1% (non-PSEB) / 0.25% (PSEB) — circle one | `_____ %` |
| **154A tax chargeable** | `A × rate` | `T = ______` |
| 154A tax **collected/deducted** (claimable) | `W` (from B.1) | `__________` |
| **Shortfall** (under-withheld) | `T − W` (if positive) | `S = ______` |

> Illustrative: export proceeds **A = PKR 2,400,000**, non-PSEB → **T = PKR 24,000** at
> 1%. If banks only withheld on part of it, say **W = PKR 9,000**, then the
> **shortfall S = PKR 15,000**. That shortfall is technically "payable" on the export
> line - but IRIS **nets the whole return**, so it normally just reduces the salary
> over-withholding refund; **no separate payment is needed** unless you want the export
> line to self-balance.

**IRIS landing spots (Part B) - the same gross figure goes in TWO places, on purpose
(this is *not* double taxation; final-tax income is excluded from normal income):**

1. **Income side:** Business > Other Revenues > "Others" (code 3128 - verify) → put
   **A** in the **MIDDLE column** "Amount Exempt from Tax / Subject to Fixed / Final
   Tax", and **0** in "Amount Subject to Normal Tax".
2. **Tax side:** Tax Chargeable/Payments > Fixed/Final Tax schedule → line **"Export of
   services u/s 154A @1%"** (code 64060285 - verify) *or* **"Export of IT/ITeS Services
   u/s 154A @ 0.25%"** (code 64060290 - verify) → enter **Receipts/Value = A**, let
   **Tax Chargeable auto-compute T**, enter **Tax Collected/Deducted = W**.
3. Leave the **"Option out of PTR"** tab **BLANK** to *stay* in the final regime.

---

## Part C - Adjustable-tax credits

**Rule:** claim a credit **only** if there is an actual CPR deposit **or** an s164
withholding certificate behind it, in your name. Pull **Maloomat / Taxpayer Profile**
first to catch everything; the higher non-filer WHT rates are just a *prompt to look* -
the credit is **whatever was actually deducted**. Don't claim an unsubstantiated line.

| Credit (label) | Section / code (verify) | Taxable value | Tax deducted (claim this) | Source / evidence | On CPR / Maloomat? |
|---|---|---|---|---|---|
| Salary tax | s149 / 64020004 | `________` | `________` | Salary certificate **+** CPR deposits | Y (CPR) |
| Foreign card spend abroad | s236Y / 64151905 | `________` | `________` | CPR ledger (often **not** auto-filled) | `___` |
| Cellphone | s236(1)(a) / 64150002 | `________` | `________` | s164 cert per number; **verify each SIM is yours** (SMS CNIC w/o dashes to **668**) | usually auto (telco) |
| Internet | s236(1)(d) / 64150005 | `________` | `________` | s164 ISP certificate (usually **not** on CPR) | often N |
| Vehicle token tax | s234 / 64130003 (Private Vehicle Tax) | `________` | `________` | **INCOME TAX line only** of the token slip | `___` |
| Profit on debt (bank profit) | s151 / (verify) | `________` | `________` | Bank profit certificate, 15% WHT | `___` |
| Cash withdrawal | s231AB / (verify) | `________` | `________` | Bank certificate (0.6% non-ATL) | `___` |
| **TOTAL ADJUSTABLE WHT** | | | **C = `______`** | | |

**Gotchas, per row:**

- **s149 salary (row 1) - the doubled pre-fill.** IRIS may **pre-fill double** the true
  figure if the employer filed its s165 withholding statement **twice**. Claim the
  **TRUE** amount = the **CPR** deposits / certificate, never the doubled pre-fill. If
  the field is editable, override it (an "auto-populated… change may require evidence"
  prompt appears → press **Yes**; certificate + CPR *are* the evidence). If locked, the
  employer must revise/withdraw the duplicate s165 at source (s165(2A) 60-day
  self-revision window - not a filing blocker; you still claim the lower true amount).
- **Cellphone (row 3).** One sub-line per number, often auto-populated. **REMOVE** any
  number that isn't yours. Minor IRIS-vs-certificate rupee differences are immaterial.
- **Internet (row 4).** The credit most likely to be **queried** - keep the s164
  certificate in your audit-defence file.
- **Vehicle token (row 5).** Claim **only** the slip's **INCOME TAX** line. The
  **motor-vehicle tax**, **professional tax**, and any **penalty** on the same slip are
  **NOT** income tax - they are **personal expenses** (Wealth Statement line "Rates /
  Taxes / Cess" 7052, see `assets/wealth-statement-worksheet.md`), not credits.

**IRIS landing spot (Part C):** Tax Chargeable/Payments > **Adjustable Tax** schedule
(plus s149 may surface separately). Detail in `06-adjustable-tax-credits.md`.

---

## Part D - Net position (refund or payable)

Bring the totals together. This is exactly what `scripts/pk_export_tax.py` prints -
use it to check your hand figures.

| Line | Formula | Value |
|---|---|---|
| Slab tax on salary | from Part A | `__________` |
| **+** 154A final tax chargeable | `T` from Part B | `__________` |
| **= Total tax chargeable** | | `TC = ______` |
| **−** Salary WHT (s149, true amount) | from Part C row 1 | `__________` |
| **−** 154A WHT collected | `W` from Part B | `__________` |
| **−** Other adjustable WHT | rest of `C` | `__________` |
| **= Total withholding** | `WH = C + W` | `WH = ______` |
| **NET POSITION** | `TC − WH` | `__________` |

- If **`TC − WH` is negative** → **REFUND** (the usual outcome of this case type:
  the local employer over-withheld salary). The refund does **not** auto-deposit -
  set a Primary bank account + full IBAN in the IRIS profile and file an **s170 refund
  application** within 2 years; see `09-refund-atl-and-aftermath.md`.
- If **positive** → **payable** (generate a PSID and pay before submitting, or let the
  export shortfall ride if the overall return still nets to refund).

> Illustrative net position: salary slab tax + 154A `T` = total chargeable; minus
> over-withheld salary + `W` ⇒ a **net refund of ~PKR 100,000** (example only). Your
> figure depends entirely on how much salary WHT was over-deducted vs the 154A
> shortfall.

**Consistency check (do this before you submit):** the **total withholding `WH`** used
here must equal the **income-tax-paid figure** you put in the Wealth Statement
Reconciliation **Outflows** ("Adjustments in Outflows" 7098, labelled "income tax
paid/deducted during the year"). And the **export income `A`** must appear in
Reconciliation **Inflows** under "Income subject to Final/Fixed Tax" (7033 - often
**not** auto-filled). If you later change a credit, change it in **both** places. See
`assets/wealth-statement-worksheet.md`.

---

## Pre-IRIS checklist

- [ ] Salary gross + slab tax computed (Part A); salary WHT taken from **CPR**, not the
      pre-fill.
- [ ] **Every** foreign receipt listed in B.1 (not just withheld ones); `A` and `W`
      totalled; PRCs requested.
- [ ] Rate chosen correctly (1% vs 0.25% PSEB), sunset re-verified for your TY.
- [ ] Shortfall `S` understood (it nets in the return; usually no separate payment).
- [ ] Every Part C credit has a CPR deposit **or** s164 certificate; SIMs verified;
      token-tax = income-tax line only; no doubled s149.
- [ ] Net position computed and cross-checked with `scripts/pk_export_tax.py`.
- [ ] `WH` and `A` noted for the Wealth Statement reconciliation.
- [ ] Audit-defence file assembled offline (certificates, CPR, contract, PRCs,
      Pakistan-source memo) - see `08-attributes-attachments-submission.md`.
