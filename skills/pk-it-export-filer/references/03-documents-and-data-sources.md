# 03 — Documents & FBR data sources

> **Scope.** This file is the *gathering* stage of an IRIS filing for a Pakistani resident
> individual with **Section 154A** foreign IT / ITeS / software-export income (often combined
> with local salary). It tells you **what to collect** and **how to pull it from FBR**, and it
> nails the single most important data point of this case type:
>
> **Your taxable export income comes from your BANK STATEMENTS (gross proceeds received), NOT
> from the FBR withholding ledger.** The ledger only shows the receipts a bank *withheld* tax on.
>
> Standing caveat: this is **preparation guidance, not formal tax or legal advice**. For the
> high-stakes or ambiguous calls (income classification, soft gift/opening-wealth figures, a
> large refund, any notice or back-year), get an advisor to sign off. See
> **10-risks-backyears-and-advisor.md** and **02-income-classification-154a.md**.

Cross-references used throughout:
**assets/filing-checklist.md** (the one-page tick-list), **06-adjustable-tax-credits.md**
(what each certificate is *for*), **07-wealth-statement-and-reconciliation.md** + **assets/wealth-statement-worksheet.md**
(the 30-June snapshots), **05-entering-income-and-final-tax.md** (where the gross figure goes), and
**scripts/pk_export_tax.py** (compute 154A tax + the withholding shortfall once you have the numbers).

---

## 0. The 60-second mental model of "where the numbers live"

| Number you need on the return | Authoritative source | NOT a valid source |
|---|---|---|
| **Export income (gross)** | Sum of **all** foreign receipts in your **bank statements** (1 Jul–30 Jun, receipt basis) | The FBR CPR ledger (it omits non-withheld inflows) |
| 154A tax **collected** (credit) | FBR **CPR / Payment Details** ledger, "Export of Services u/s 154A" | Your own estimate |
| Salary income | Employer **salary tax certificate** | The pre-filled IRIS figure alone |
| Salary tax **withheld** (s149 credit) | **CPR** deposits (cross-check the certificate) | The IRIS pre-fill (it can be **doubled** — see §3 and 06) |
| Phone / internet / card / token credits | **s164 certificates** + CPR / Maloomat | Memory or bank app screenshots alone |
| Wealth-statement asset values | Bank **30-June snapshots**, purchase papers (at **cost**) | Current/market value |

> **Golden rule.** Income is driven by *money received* (bank statements). Credits are driven by
> *tax actually deducted and on FBR record* (CPR + s164 certificates). Never let the CPR cap your
> declared income, and never claim a credit you can't evidence.

---

## 1. Master gathering checklist

Use this alongside **assets/filing-checklist.md**. Tick each item; note the date range it covers.

### A. Income documents
- [ ] **Salary tax certificate(s)** — one per employer for the tax year. Must show **gross salary**
      and **tax deducted u/s 149**. (Drives the *normal-slab* side; see 05 and 06.)
- [ ] **Foreign services / consulting contract** — the agreement(s) with your foreign client(s).
      This is the **single most important classification document**: an independent
      service-export contract (invoices, your own costs, no employee benefits) supports **s154A**;
      a genuine employment contract points to **salary**. See **02-income-classification-154a.md**.
- [ ] **Invoices** raised to the foreign client(s) for the year (back up the receipts).
- [ ] **Bank statements** — see §2 below (the income engine).
- [ ] **PRCs (Proceeds Realization Certificates)** — see §4 (prove banking-channel realisation
      and reveal each receipt's **purpose code**).

### B. Withholding / credit evidence (only claim what is genuinely yours AND on record — see 06)
- [ ] **CPR / Payment Details ledger** exported from IRIS — see §3.
- [ ] **Maloomat / Taxpayer Profile** pull — see §5 (the catch-all).
- [ ] **s164 certificate — telco (cellphone)** s236(1)(a), one per number you own.
- [ ] **s164 certificate — internet ISP** s236(1)(d) (usually **NOT** in the CPR — get it from the ISP).
- [ ] **s164 certificate — foreign-currency card** s236Y (often not auto-filled — from the CPR/bank).
- [ ] **Vehicle token-tax slip** (s234) — and read **only the "INCOME TAX" line** off it (see §6).
- [ ] **Bank profit certificate** (s151, 15% WHT) if you held a profit-bearing/savings account.
- [ ] **Cash-withdrawal certificate** (s231AB, 0.6% non-ATL) if applicable.

### C. Wealth-statement evidence (assets at **cost**, as at 30 June — see 04)
- [ ] **30-June closing snapshot** for **every** bank/wallet account (closing balance).
- [ ] **30-June opening snapshot** (prior year's closing) — anchors the reconciliation.
- [ ] **Vehicle purchase papers** (cost, not market value).
- [ ] **Property / other asset** purchase documents at cost (if any).
- [ ] **Bank trail for gifts/transfers** given or received (the softest numbers — see 04).
- [ ] **Opening-wealth pack** for a **first-time** filer (gift cheques received, asset papers,
      prior 30-June balances) — there is no prior wealth statement on file to anchor opening wealth.

### D. Identity / form prerequisites
- [ ] CNIC (placeholder format **`XXXXX-XXXXXXX-X`**) and IRIS login.
- [ ] IRIS profile **Primary bank account + full IBAN** set (needed for the refund — see 10).
- [ ] **IRIS inbox enumerated** — list every notice (year + section + due date) *before* you file;
      a 114(4) notice changes which task you open. See **04-iris-form-and-notice.md** and 10.

---

## 2. Bank statements — the income engine (the critical point)

**Your s154A export income = the sum of ALL foreign proceeds CREDITED to your account(s)
between 1 July and 30 June (receipt basis), gross, before any bank deduction.**

How to assemble it:

1. **List every account** that received foreign inflows (and every wallet). Don't assume one
   account caught everything.
2. For each account, pull the **full-year statement** and **flag every foreign credit** —
   incoming wire / remittance / IBFT from the client or the payment platform.
3. **Sum the gross amounts** (the amount credited; if the bank withheld 154A on an inflow, use the
   gross *before* that deduction — the PRC shows gross vs. net).
4. That total is the figure you enter as export income in IRIS (Business > Other Revenues, and the
   Fixed/Final Tax schedule "Receipts/Value"). See **05-entering-income-and-final-tax.md**.
5. Feed the gross total and the PSEB status into **scripts/pk_export_tax.py** to compute the 1%
   (or 0.25% PSEB) tax and the **withholding shortfall** (gross tax minus what the CPR shows was
   collected). Re-verify the PSEB **0.25%** rate and its sunset for your tax year (see 02 and 10).

> ### Why the CPR can't give you the income figure
> Banks deduct 154A **only when the inflow is purpose-coded as IT/services export**. When a
> foreign receipt lands as a **plain / home remittance** (no export purpose code), the bank
> **does not withhold** — so that receipt **never appears in the CPR**. The CPR ledger therefore
> lists *only the withheld receipts*. If you took income from the CPR you would **understate** it.
> The practical consequence: the 154A credit you can claim (from the CPR) is usually **less than
> the full 1%**, leaving a small 1% **shortfall** that normally nets against over-withheld salary
> into a **refund** — IRIS nets the whole computation, so no separate payment is usually needed.
> See **05-entering-income-and-final-tax.md** and **scripts/pk_export_tax.py** for the netting math, and §4 (PRCs) to re-purpose
> receipts going forward.

### Partial statements are usually fine
You do **not** always need a pristine 365-day statement for every account. It is acceptable to
work from **partial statements** *provided that*:
- your **income total is complete** (every foreign receipt is captured — reconcile to invoices/PRCs), **and**
- you have the **exact 30-June opening and closing snapshots** for each account (the wealth
  statement needs the balances *at the snapshot date*, not the daily history).

Keep whatever you used in the offline audit-defence file (see §7). Use the **IBAN/account number
that was valid at the snapshot date** — if an account number later changed, the wealth statement
still uses the *old* one for that 30-June (see 04).

---

## 3. The FBR CPR / "Payment Details" withholding ledger

The CPR (Computerized Payment Receipt) ledger is FBR's record of **every amount withheld and
deposited against your CNIC**, line by line, **by section**. It is the authoritative source for
the **credit** side (how much tax was actually collected), and for the 154A **tax collected**
figure specifically.

**How to export it from IRIS (verify the live menu — labels drift):**
1. Log in to **IRIS** → top menu, open **Payments** (sometimes shown as **"Payment Details"** /
   **"CPR Utilization"** / under **Declaration**).
2. Filter by the **Tax Year** you are filing.
3. You'll see a row per deposit: **CPR No., date, section/collection code, taxable value, tax
   amount, withholding agent**. Look for **"Export of Services u/s 154A"** (collection code
   **64070201** — *verify on the live ledger*) for your export deductions, and **s149** rows for
   salary.
4. **Export / download** the ledger (Excel/PDF) and keep it.

What to pull off it:
- **154A tax collected** → the credit you enter as "Tax Collected/Deducted" on the Fixed/Final Tax
  schedule (see 05).
- **s149 salary tax** → cross-check against the salary certificate. **GOTCHA:** the IRIS pre-fill
  for s149 can be **double** the true figure if the employer filed its withholding statement
  twice. **The CPR (actual deposits) is the truth — claim the CPR amount, never the doubled
  pre-fill.** See **06-adjustable-tax-credits.md** for the override procedure and the employer
  s165(2A) revision note.
- Any **s236Y / s236 / s234 / s151 / s231AB** rows you'd otherwise miss.

> The CPR is *complete for withheld amounts* but *silent on non-withheld inflows* — exactly why §2
> insists income comes from the bank statements, not here.

---

## 4. PRCs — Proceeds Realization Certificates (one per foreign receipt)

A **PRC** is issued by the **authorized-dealer bank** and certifies that a specific foreign receipt
was **realised through banking channels**. For a 154A filer they do two jobs:

1. **Support final-tax status** — s154A's final-tax treatment is conditional on proceeds being
   **repatriated through banking channels** (commonly **≥80%** — verify for your year). PRCs are
   your proof. See 02-income-classification-154a.md for the conditions.
2. **Reveal the purpose code** of each receipt — **export of services** vs. a plain **home
   remittance**. This explains *why* the CPR (§3) missed some receipts, and tells you which
   inflows to get **re-coded as IT export** going forward (so the bank withholds correctly and you
   shrink the shortfall — and, post-**PSEB** registration, at **0.25%**).

**How to get them:** request **one PRC per foreign receipt** from each receiving bank (some banks
issue a consolidated PRC for the period — acceptable if it itemises each receipt and purpose code).
Keep all PRCs in the offline audit-defence file.

---

## 5. Maloomat / Taxpayer Profile — the catch-all

**Maloomat** (a.k.a. **Tax Profile / Taxpayer Profile**) is FBR's aggregated view of
**third-party withholding and transactions reported against your CNIC** — telco, banks, vehicle,
utilities, property, etc. Use it as a **completeness check** so you don't miss a credit you're
entitled to.

**How to access (verify the live path):**
- Inside **IRIS**: look for **"Maloomat" / "Tax Profile"** in the menu, or
- Via **FBR Tax Asaan** app / the **FBR Maloomat** portal, logged in with your credentials.

Reconcile Maloomat against your CPR and your s164 certificates. If Maloomat shows a withholding
you have a certificate for but it's missing from the return — claim it (with evidence). If it shows
something that **isn't yours** (e.g. a phone number you don't own), **do not claim it** and remove
any auto-prefill (see the cellphone note in §6 and 06).

---

## 6. s164 withholding certificates & the token slip (read them carefully)

Each adjustable-tax credit should trace to a **s164 certificate** *or* an actual CPR deposit
(see **06-adjustable-tax-credits.md** for full treatment). Gather:

- **Cellphone — s236(1)(a):** often **auto-populated** from telco data, one sub-line per number.
  **Verify each number is actually yours** before claiming. Check which SIMs sit on your CNIC:
  **SMS your CNIC (no dashes) to 668** (PTA) for the full list. **Remove any number you don't own.**
  Tie each kept line to its s164 certificate; minor IRIS-vs-certificate rupee differences are immaterial.
- **Internet — s236(1)(d):** usually **NOT in the CPR** (private ISP). Get the **s164 certificate
  from the ISP** and enter it. This is the credit most likely to be **queried** — keep the certificate.
- **Foreign-currency card — s236Y:** tax (~10%) on foreign card spend; often **not auto-filled** —
  read the **taxable value + tax** off the CPR/bank statement.
- **Vehicle token-tax slip — s234 ("Private Vehicle Tax"):** **claim ONLY the line labelled
  "INCOME TAX"** on the slip. The **motor-vehicle tax, professional tax, and any penalty** on the
  same slip are **NOT income tax** — they are **personal expenses** (they go on the Wealth
  Statement's personal-expenses screen, line "Rates/Taxes/Cess", not as a tax credit). See 04 and 06.

> **Rule:** only claim a credit backed by a deposit or a s164 certificate. The higher *non-filer*
> withholding rates are a **prompt to go claim**, not the amount — the credit is **whatever was
> actually deducted** per the certificate/CPR.

---

## 7. The offline audit-defence file (IRIS won't store most of this)

The IRIS **Attachment** tab is **not** a general document upload — it exposes only specific
categories (business financial statements; capital-asset/7E/exemption evidence). A s154A
final-tax filer with no normal-tax business profit usually attaches **nothing** there (see
**04-iris-form-and-notice.md**). So assemble **one offline folder**, produced only on an FBR
query (s177/s122). Put in it:

- Salary certificate(s) + the **CPR ledger**.
- The **export contract** + **all invoices/receipts** + **all PRCs**.
- Every **s164 / withholding certificate** (telco, internet, card, token slip, bank profit).
- The **opening-wealth pack** (first-time filers especially).
- The **gift/transfer bank trail** (recipient CNICs for genuine gifts).
- A **one-page "Pakistan-source" memo** (work performed in Pakistan for a foreign client is
  Pakistan-source business income under s101; 154A is a domestic export regime; hence a s116A
  Foreign Income & Assets Statement is generally **not** triggered — see 08/09).

> If IRIS forces a **Final Accounts (code 3000)** attachment because a Business head is populated,
> attach a **simple one-page export-receipts statement** (gross proceeds for the year). See 05.

---

## 8. Quick "did I get everything?" pass

- [ ] Income total comes from **bank statements** (every foreign receipt), reconciled to
      **invoices/PRCs** — *not* the CPR.
- [ ] **CPR exported**; 154A tax-collected and s149 figures read off it (s149 **not** doubled).
- [ ] **Maloomat** cross-checked for missed credits and for prefilled items that aren't yours.
- [ ] All **s164 certificates** in hand (telco, internet, card); **token slip** "INCOME TAX" line isolated.
- [ ] **30-June opening + closing snapshots** for every account; asset values at **cost**.
- [ ] **PRCs** requested for every foreign receipt.
- [ ] **IRIS inbox enumerated** (notices) and **Primary IBAN** set for the refund.
- [ ] Everything filed in the **offline audit-defence folder** (§7).

Next: classify the income (**02-income-classification-154a.md**), then enter it
(**05-entering-income-and-final-tax.md**) and compute with **scripts/pk_export_tax.py**.
