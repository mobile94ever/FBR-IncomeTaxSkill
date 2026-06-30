# 03 — Filing the Annual Income Tax Return

> This is **Step 2** (the core act). Output: a submitted Form 114(1) return for one tax year, with the Wealth Statement attached, moved to your Completed Tasks. This file covers the return itself; the wealth statement has its own file (`04-wealth-statement.md`) because it's where people get stuck.

## Table of contents
- [Which form applies](#which-form)
- [Which tax year are you filing?](#which-year)
- [The end-to-end IRIS sequence](#sequence)
- [Tab-by-tab walkthrough](#tabs)
- [How the withholding-tax credit works](#withholding)
- [Where the foreign-employer salary goes](#foreign-placement)
- [Submitting and verifying](#submit)
- [What a successful submission looks like](#success)

---

## Which form applies <a name="which-form"></a>

A salaried individual files the **Form 114(1) "Return of Income filed voluntarily,"** completed through the simplified salaried declaration known as **114(I)**.

FBR's own eligibility rule for the salaried form: persons deriving income **only from salary and other sources, where salary is more than 50% of total income**, can use this simplified form. This user (salary is the only income) clearly qualifies.

If salary were **not** more than 50% of income (e.g., large business or rental income alongside), the **Normal Return** form would apply instead, with additional heads of income. For this user, the salaried return is correct.

---

## Which tax year are you filing? <a name="which-year"></a>

Pakistan's tax year runs **1 July – 30 June** and is named for the year in which it **ends**.

- **Tax Year 2025** = income earned **1 July 2024 – 30 June 2025**. (This is the year a first-time filer in mid-2026 files to get onto the current ATL.)
- **Tax Year 2026** = income earned **1 July 2025 – 30 June 2026**. Filable only after 30 June 2026, once FBR opens the form.

Select the correct year in IRIS at the start — the slab rates, the surcharge rate, and the wealth-statement opening/closing dates all key off it. See `06-tax-rates-slabs.md` for the year-specific numbers.

---

## The end-to-end IRIS sequence <a name="sequence"></a>

1. Log into **iris.fbr.gov.pk**.
2. Open the **Declaration** menu → choose **"114(1) Return of Income filed voluntarily."**
3. **Select the Tax Year** (e.g., 2025). IRIS creates a draft return.
4. Fill **Income from Salary**.
5. Open **Tax Chargeable / Computations** and click **Calculate** so IRIS applies the slab.
6. Open **Adjustable Tax / Tax Already Paid** and enter all withholding already deducted from you (so it credits against the computed tax).
7. If tax remains payable, **generate a PSID, pay it**, and let the CPR attach (see `08-payments-psid-cpr.md`).
8. Complete the **Wealth Statement (116)** and make the **Reconciliation balance** (see `04-wealth-statement.md`). IRIS will not submit a return whose wealth doesn't reconcile.
9. **Submit** the return (and the wealth statement) — entering your PIN to verify.
10. Confirm both forms moved to **Completed Tasks**.

---

## Tab-by-tab walkthrough <a name="tabs"></a>

The exact tab labels vary slightly year to year, but the salaried return always contains these logical sections. (Field labels are stable; any internal numeric field codes are not asserted here — verify against the live form. See `10-field-reference.md` for the field map and the caveat about codes.)

### Income from Salary
- Enter **gross salary** for the tax year (sum of all salary received 1 July – 30 June, in PKR).
- For a domestically employed person this comes off the **employer salary certificate**. For a **foreign-employer remote worker paid in PKR** (this user), use the **total PKR credited to the bank** across the year as the salary figure (corroborated by bank statements), since there is no Pakistani employer certificate.
- Salary sub-components (basic, allowances, bonus, etc.) may be itemised; for a simple foreign-salary case the annual total under salary is the key figure.

### Tax Chargeable / Computations
- IRIS computes the slab tax on taxable income when you click **Calculate**.
- It also adds the **surcharge** automatically if taxable income exceeds the threshold (Rs. 10 million — see `06-tax-rates-slabs.md`).
- This tab shows your **gross tax liability** before credits.

### Adjustable Tax / Tax Already Paid
- Enter every amount of tax **already withheld** from you during the year (each becomes a credit). See [withholding](#withholding) below.
- **Domestic employees — the Section 149 credit:** your employer deducts tax monthly under **§149** and reports it; claim it on the **"Salary of Employees u/s 149"** line, supported by your salary certificate — for a fully-withheld salaried person this usually nets the return to near-zero or a refund. **WATCH THE PRE-FILL TRAP:** IRIS may pre-populate **both** your salary **and** the §149 credit. Verify against the certificate and do **not** enter either a second time — a duplicated salary inflates income and breaks the wealth reconciliation, and a duplicated/doubled credit overstates tax paid and can be auto-flagged or blocked. If the pre-filled §149 amount looks doubled, claim the **true certificate/CPR figure**.
- **Common adjustable withholding credits to look for** (claim ONLY what you were actually charged, cross-checked to Maloomat):
  - **§149** — salary
  - **§151** — profit on debt / bank deposits
  - **§236** — telephone / mobile / internet bills (adjustable)
  - **§234** — annual vehicle **TOKEN** tax, listed **separately** from **§231B** (vehicle purchase / registration / transfer)
  - **§236C / §236K** — property sale / purchase (only if transacted)
  - Note **§231AB** (cash withdrawal) exists but **ATL filers are exempt**, so for a filer it should be **~zero**.
  - For a typical salaried/remote worker the usual credits are **§236 telecom + §151**.
- For a foreign-salary worker, note there is usually **no salary withholding** (a foreign employer doesn't operate Pakistani payroll tax), so the **full slab tax typically falls due at filing** — budget for this.

### Tax Reductions / Credits / Exempt income (as applicable)
- Any eligible tax credits or reductions are entered here. For a simple salaried case there are often none; don't invent credits.

### Computation / Tax Payable
- IRIS nets gross tax minus credits/withholding to show **tax payable or refundable**. If payable, generate and pay a PSID before submission.
- If the result is **refundable**, note it is **not** paid out automatically: you must set a **Primary bank account + matching IBAN in your own name** in the IRIS profile and file a **separate §170 refund application** (see `08-payments-psid-cpr.md` / the refund subsection in `06-tax-rates-slabs.md`). A late filer is not entitled to the refund until on the ATL.
- A return already filed can be **revised under §114(6)** (conditions apply) — use a professional for anything that **reduces tax or increases the refund**, as those revisions carry extra scrutiny/approval requirements.

### Wealth Statement (116)
- A linked mandatory form. Covered fully in `04-wealth-statement.md`.

---

## How the withholding-tax credit works <a name="withholding"></a>

Withholding tax (WHT) that others already deducted from you during the year is **adjustable** — it reduces your final bill rupee-for-rupee. To claim it you must **enter it in the Adjustable Tax tab**, with the amount supported by a certificate.

Where to get the figures:
- **Bank profit / savings:** the bank's **withholding tax certificate** (annual) and your statements.
- **Mobile / internet:** carrier tax certificate or summed from bills (advance tax on telecom).
- **Vehicle:** token tax / registration receipts showing advance tax.
- **Electricity:** the WHT line on commercial/industrial bills (usually n/a for ordinary domestic users below thresholds).
- **Cross-check everything against FBR Maloomat** (`02-registration-iris.md`) so nothing is missed.

If you forget to enter WHT you actually paid, you simply **overpay** (or under-claim a refund). This is one of the most common ways filers leave money on the table.

---

## Where the foreign-employer salary goes <a name="foreign-placement"></a>

**Short answer: under "Income from Salary," as normal Pakistan-source salary.** It does **not** go in the "Foreign Income / Foreign Sources" tab, and it is **not** exempt.

The full reasoning — Section 101 (Pakistan-source because the employment is *exercised in Pakistan*), why Section 102's foreign-salary exemption does **not** apply, the separate IT-export final-tax regime and when it would (and wouldn't) apply, the Pakistan–Germany treaty, and the remittance shield — is in **`05-foreign-salary-classification.md`**. This is the highest-stakes decision in the whole filing; read that file before finalising where the income sits.

---

## Submitting and verifying <a name="submit"></a>

1. Ensure the **wealth reconciliation balances** (IRIS blocks submission otherwise).
2. Ensure any **tax payable has been paid** (CPR reflected) — you generally can't submit with an unpaid balance.
3. Click **Submit**. IRIS asks for your **PIN** (the verification PIN tied to your account) to authenticate the submission.
4. IRIS records the submission and issues an **acknowledgement**.

---

## What a successful submission looks like <a name="success"></a>

You know the return is filed when:

- Both the **114(1) return** and the **116 wealth statement** have moved from **Draft** to **Completed Tasks**.
- You can view/print the **acknowledgement** (and the computation) from Completed Tasks.
- (Soon after) your **ATL status** updates — immediately for on-time filers heading into the next list, or after paying the **Section 182A surcharge** for late filers, reflected on the next **Monday** ATL update. Verify via SMS to **9966** or the FBR ATL portal (see `07-atl-deadlines-surcharge.md`).

Filing the return is the act; appearing on the ATL is the result that makes the user a **filer**.
