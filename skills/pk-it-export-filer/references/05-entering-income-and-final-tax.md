# 05 - Entering income + the section 154A final tax

How to enter the two income streams of this case type into the FBR IRIS return and
let the form compute the right tax: **local salary on normal slabs** and **foreign
IT/ITeS/software export proceeds as section 154A final tax**. This is the most
mistake-prone step of the whole filing, so follow the click-paths exactly.

> Standing caveat: this is preparation guidance, not formal tax or legal advice. For
> the classification call (employee-salary vs s154A export, see
> `02-income-classification-154a.md`), a large refund, or any ambiguous figure, get an advisor's
> sign-off before you submit.
>
> IRIS field/section CODES, Task numbers, rates, and slabs **drift between form
> versions and tax years**. Every code below is given as a convenience next to the
> **stable field LABEL** - trust the label, treat the code as a hint, and confirm the
> current FBR position for *your* tax year. Numbers marked **(verify on the live form)**
> must be re-checked.

---

## 0. The mental model: two streams, one return, never mixed

| Stream | Regime | Income head (where the rupees of income go) | Tax computed in |
|---|---|---|---|
| Local-employer **salary** | Normal slab tax (NTR) | Income from Salary | the slab table, automatically |
| Foreign **IT/ITeS/software export** proceeds (s154A) | **Final** tax 1% (or 0.25% if PSEB) | Business > Other Revenues > "Others" (in the **final/fixed** column) | Fixed/Final Tax schedule |

Key idea: the two streams are **kept apart in the computation**. Salary drives the
progressive slab tax; export proceeds are taxed at a flat final rate and are
**excluded from normal taxable income**. You do *not* add export proceeds to salary
and run them through the slabs. IRIS does the separation for you **only if** you place
each figure in the correct column. The whole job here is putting numbers in the right
boxes.

Form/task reminder: on a 114(4) on-notice form (commonly "Task 2113" - **verify**)
there is no dedicated 154A income line, so export income goes under **Business > Other
Revenues**; the Fixed/Final Tax schedule and the s116 Wealth Statement are still
present. A voluntary individual-normal form (commonly "Task 2176" - **verify**) may
have a dedicated 154A line. A salary-only form (commonly "Task 2179") is the **wrong**
form when there is export income. See `04-iris-form-and-notice.md` for picking the
form.

---

## 1. Salary -> Income from Salary head

Left-nav: **Data > Employment > Salary** (the "Income from Salary" head).

1. There is a **total** line, **"Salary" / total (code 1000)** - this is an
   **auto-sum**, you do not type into it.
2. Enter the salary into the component line **"Pay, Wages or Other Remuneration
   (including Arrears)" (code 1009)**, in the **"Amount Subject to Normal Tax"**
   column. Use the **total salary** from your employer's salary certificate /
   s149 statement.
   - If you genuinely had exempt or separately-taxed salary components (rare for this
     case type), they go to their own columns; for the standard case put the whole
     figure under Normal Tax.
3. The head total (1000) rolls up automatically and this is what feeds the slab table
   under Tax Chargeable.

> The salary tax already withheld by the employer (s149) is **not** entered here - it
> is an **adjustable-tax credit**, claimed separately on the Adjustable Tax schedule.
> See `06-adjustable-tax-credits.md`, including the **double-prefill gotcha** where
> IRIS pre-loads the s149 credit at *twice* the true amount because the employer filed
> its withholding statement twice. Claim the **CPR-true** amount, never the doubled
> pre-fill.

---

## 2. s154A export INCOME -> Business > Other Revenues > "Others"

This is the **income-statement side** of the export stream. It records *how much you
earned*; it does **not** by itself compute the tax (that is Step 3).

Left-nav: **Data > Business > Other Revenues**.

1. Find the line **"Others" (code 3128)**.
2. Put the **full gross export proceeds received in the tax year** in the **MIDDLE
   column: "Amount Exempt from Tax / Subject to Fixed / Final Tax"**.
3. Put **0** in the **"Amount Subject to Normal Tax"** column.

This placement is what keeps export income **out of the slab tax**. If you mistakenly
put it in the Normal Tax column, IRIS will pile it on top of your salary and tax it at
slab rates - wrong, and usually a large over-statement of tax.

> **What counts as the income figure - the single most important number on the
> return.** It is the **GROSS sum of ALL foreign receipts credited to your account
> within the tax year (1 Jul - 30 Jun)**, on a **receipt basis** - every inflow from
> the bank statements, **not** only the receipts on which a bank deducted 154A tax.
> Banks frequently do **not** withhold 154A when an inflow is not purpose-coded as IT
> export (it lands as a plain "home remittance"). The CPR ledger therefore shows only
> the *withheld* receipts and **understates** your real income. Sum the bank statements
> yourself. See `scripts/pk_export_tax.py` to total receipts and compute the tax, and
> request a **PRC (Proceeds Realization Certificate)** per receipt - it reveals each
> inflow's purpose code (export vs home remittance) and proves banking-channel
> realisation. See `03-documents-and-data-sources.md`.

A note on `7F` / business expenses: as a pure s154A final-tax filer you have **no
normal-tax business profit**, so you do **not** fill in a business P&L, expenses, or
the 7F (super-tax) screens for this income. Other Revenues + the Fixed/Final schedule
is the entire footprint.

---

## 3. s154A TAX -> the Fixed/Final Tax schedule

This is where the tax on the export stream is actually computed.

Left-nav: **Data > Tax Chargeable/Payments > Fixed/Final Tax**.

Pick the line matching your PSEB status:

| Your status | Line label (verify on live form) | Code (hint) | Rate |
|---|---|---|---|
| **Not** PSEB-registered | "Export of services u/s 154A @ 1%" | 64060285 | 1% |
| **PSEB**-registered | "Export of IT/ITeS Services u/s 154A @ 0.25%" | 64060290 | 0.25% |

Then, on that line:

1. **Receipts / Value**: enter the **gross export proceeds** - the **same figure** you
   put in Other Revenues in Step 2.
2. **Tax Chargeable**: **auto-computes** at 1% (or 0.25%). Do not override.
3. **Tax Collected / Deducted**: enter **what the banks actually withheld** - the
   total 154A deduction from the **CPR ledger** (collection code 64070201, CPRs labelled
   "Export of Services u/s 154A").

> **Why the same gross figure appears twice (Other Revenues *and* the Fixed/Final
> schedule) and this is NOT double taxation.** The Other Revenues entry records the
> income in the *final/fixed* column, which IRIS **excludes** from normal taxable
> income. The Fixed/Final schedule then applies the flat 1% (or 0.25%) to that same
> base. The income is counted once for *disclosure* and taxed once at the *final*
> rate; it never enters the slab table. This two-place mechanism is **by design**.

> **The shortfall, and why you usually still get a refund.** Because banks under-deduct
> (Step 2 note), your *Tax Chargeable @1%* on the full gross is often **larger** than
> the *Tax Collected* the CPR can back. The difference is a 154A **shortfall** that
> IRIS shows as "payable" on the export line. You normally do **not** pay it
> separately: IRIS nets the **entire** return, and the **over-withheld salary tax**
> (s149) typically swamps the small export shortfall, leaving a **net refund**. Only if
> you specifically want the *export line itself* to self-balance would you pay the
> shortfall via a PSID. For the netting and refund mechanics see Step 5 and
> `09-refund-atl-and-aftermath.md`.

### Stay in the final regime: leave "Option out of PTR" BLANK

The form has an **"Option out of PTR"** tab (PTR = Presumptive/Final Tax Regime).
**Leave it blank.** Opting out is an *affirmative* action that pushes the export income
into normal tax - the opposite of what you want. Doing nothing keeps you in the s154A
final regime, which is correct for this case type.

> PSEB rate sunset: the 0.25% concessional rate has a legislated expiry that has been
> moved more than once; the current working position is an extension to **~30 Jun 2029**
> (per Budget 2026-27). **Re-verify the current sunset and the live rate for your tax year
> before relying on 0.25%** — it has been changed before. If your year falls after a
> sunset with no extension, the rate reverts to 1%. The non-PSEB rate is 1%.

---

## 4. Adjustable-tax credits and the Wealth Statement (cross-refs)

- **Adjustable-tax credits** (salary s149, foreign-card s236Y, phone/internet s236,
  vehicle-token s234, bank-profit s151, cash-withdrawal s231AB) are entered on the
  **Adjustable Tax** schedule, **not** here. Claim only what is on FBR record / a s164
  certificate. Full method and gotchas: **`06-adjustable-tax-credits.md`**.
- The **gross export income must also be carried into the Wealth Statement
  reconciliation** as "Income subject to Final/Fixed Tax" (it is often **not**
  auto-filled there), and the **total withholding** must be entered as an outflow.
  See **`07-wealth-statement-and-reconciliation.md`** and **`assets/wealth-statement-worksheet.md`**.
- **Attributes tab**: set Business Sector-1 = "Exporter - Information Technology" and
  Residence Status = Resident. See `04-iris-form-and-notice.md`.

---

## 5. After "Calculate": what the Computations screen should show

Go to **Tax Chargeable/Payments > Computations** and press **Calculate**. Sanity-check:

1. **Gross income is split**: total income separates into a **Normal-Tax** portion
   (your salary) and a **Final/Fixed-Tax** portion (the export proceeds). They are
   shown distinctly, not merged.
2. **Taxable Income (normal) = salary only.** The export proceeds must **not** appear
   inside the normal Taxable Income figure. If they do, you put them in the wrong
   column in Step 2 - go fix it.
3. **Tax Chargeable** = **slab tax on the salary** **+** **154A final tax on the export
   proceeds** (1% or 0.25%), as two distinct components.
4. **Withholding / tax already paid** = s149 salary tax (CPR-true) + 154A bank
   deductions + every other claimed adjustable credit.
5. **Admitted / Refundable**: Tax Chargeable minus withholding. For this case type,
   because the employer over-withheld salary, this is normally a **net refund (a
   negative payable / a refundable figure)**. The refund does **not** auto-deposit -
   set a Primary IBAN and file a s170 application; see `09-refund-atl-and-aftermath.md`.

If the numbers don't break down this way, the usual cause is a mis-placed column in
Step 1, 2, or 3.

---

## 6. Worked GENERIC example (illustrative round numbers only)

> These are **made-up illustrative figures**, not anyone's real filing. Use your own
> certificate/CPR/bank figures and **verify the live slabs and rate for your tax
> year** (slab table not reproduced here - confirm on the live form / FBR for your TY).

Assume a resident individual, **not** PSEB-registered (so 1%), for one tax year:

- Local salary (per salary certificate): **PKR 2,000,000**
- Salary tax withheld by employer (s149, per CPR): **PKR 200,000** *(employer
  over-withheld; illustrative)*
- Foreign IT-export proceeds credited in the year (sum of ALL bank receipts):
  **PKR 2,400,000**
- 154A tax the banks actually withheld (CPR; only some receipts were purpose-coded):
  **PKR 18,000**

Entries:

| Step | Screen / line | Column | Value |
|---|---|---|---|
| Salary income | Salary > "Pay, Wages..." (1009) | Amount Subject to Normal Tax | 2,000,000 |
| Export income | Business > Other Revenues > "Others" (3128) | Amount Exempt / Subject to Final Tax | 2,400,000 |
| (same line) | Others (3128) | Amount Subject to Normal Tax | 0 |
| Export tax | Fixed/Final > "Export of services u/s 154A @ 1%" | Receipts / Value | 2,400,000 |
| (same line) | -> Tax Chargeable (auto, 1%) | (auto) | 24,000 |
| (same line) | -> Tax Collected / Deducted | from CPR | 18,000 |
| Salary credit | Adjustable Tax > Salary u/s 149 (see `06`) | Tax Collected | 200,000 |
| Option out of PTR | tab | - | **leave BLANK** |

Resulting Computations (rate placeholders - **verify slabs on the live form**):

- **Normal Taxable Income** = 2,000,000 (salary only; export excluded).
- **Slab tax on salary** = say **PKR 150,000** *(placeholder - **verify current slabs
  for your TY**)*.
- **154A final tax** = 1% x 2,400,000 = **24,000**.
- **Total Tax Chargeable** = 150,000 + 24,000 = **174,000**.
- **Total withholding claimed** = 200,000 (s149) + 18,000 (154A) = **218,000**.
- **Export shortfall** = 24,000 chargeable - 18,000 collected = **6,000** "payable" on
  the export line - but it is **absorbed** by the salary over-withholding.
- **Net position** = 174,000 - 218,000 = **(44,000)** -> a **refund of ~PKR 44,000**
  (illustrative). No separate payment is required; IRIS nets the whole return. File the
  s170 refund (`09`).

The takeaways the example shows: (a) export proceeds never enter the slab base;
(b) the gross export figure deliberately appears in two places; (c) the bank
under-deduction creates a small export shortfall that the over-withheld salary covers,
producing the characteristic net refund of this case type.

---

## 7. Quick checklist for this screen

- [ ] Salary in **Pay/Wages (1009), Normal Tax column**; head total (1000) auto-sums.
- [ ] **Full gross** export proceeds (sum of ALL foreign receipts, receipt basis) in
      **Other Revenues > Others (3128)**, **Final-Tax column**, **0** in Normal Tax.
- [ ] Same gross figure on the **Fixed/Final** 154A line (1% or 0.25% per PSEB status).
- [ ] **Tax Collected** on that line = total 154A withheld per **CPR** (not 1% of gross).
- [ ] **Option out of PTR** left **BLANK**.
- [ ] s149 salary credit = **CPR-true** amount (watch the double pre-fill) - on the
      Adjustable Tax schedule, see `06-adjustable-tax-credits.md`.
- [ ] After Calculate: salary only in normal Taxable Income; two tax components; net
      refund makes sense.
- [ ] Export income also carried into the Wealth reconciliation - see `08` /
      `assets/wealth-statement-worksheet.md`.

Sources for the rate/sunset position (re-verify for your tax year):
[Board of Investment - 1% / tax-credit note](https://invest.gov.pk/node/1550),
[Business Recorder - reduced final-tax rate for PSEB exporters](https://www.brecorder.com/news/40187354/it-it-enabled-services-reduced-rate-of-final-tax-provided-to-exporters-registered-with-pseb),
[FBR Withholding Income Tax Rate Card](https://download1.fbr.gov.pk/Docs/20258181281745641WHT-RateCard.pdf).
