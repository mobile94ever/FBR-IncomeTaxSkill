# 10 — IRIS Field & Navigation Reference

> A field-level map of where things go in IRIS for a salaried return, so the skill can guide the user to the exact place. **Important caveat about codes:** IRIS field **labels and navigation** are stable and used below. Internal **numeric field/section codes** drift between years and are *not* asserted here as gospel — where a number is mentioned it's marked *(verify on the live form)*. Always trust what the live IRIS screen shows over any hard-coded number.

## Table of contents
- [Top-level navigation map](#nav)
- [Registration (Form 181) fields](#181)
- [Return (114(1)) sections and what goes where](#114)
- [Wealth Statement (116) sections](#116)
- [e-Payment fields](#epay)
- [The codes caveat, expanded](#codes)

---

## Top-level navigation map <a name="nav"></a>

```
iris.fbr.gov.pk (login: CNIC + password, verify actions with PIN)
├── Registration            → Form 181 (new registration / modification)
├── Declaration
│   ├── 114(1) Return of Income filed voluntarily   ← the salaried return
│   │   ├── Income from Salary
│   │   ├── Tax Chargeable / Computations
│   │   ├── Adjustable Tax / Tax Already Paid
│   │   ├── Tax Reductions / Credits / Exempt (as applicable)
│   │   ├── Computation / Tax Payable
│   │   └── Wealth Statement (116)  ← linked, mandatory
│   └── 116A Foreign Income & Assets Statement (only if thresholds met)
├── e-Payments              → create PSID (Income Tax / Misc-182A surcharge)
├── Drafts                  → in-progress tasks (e.g., 181, 114) to Edit
├── Completed Tasks         → granted registration / submitted returns
└── Inbox / Outbox          → notices (e.g., 114(4)) and FBR correspondence
```

---

## Registration (Form 181) fields <a name="181"></a>

| Tab | Fields |
|-----|--------|
| **Personal** | CNIC, name (as per CNIC), DOB, cell, email, residential address |
| **Property** | Residential address (from utility bill) to confirm residence |
| **Link / Source of income** | Add source → select **"Salary"** |
| **Bank account** | IBAN (optional at registration, useful later) |
| **Attachments** | CNIC copy, utility bill (address proof) |

Outcome to look for: **Completed Tasks → "181 (Order to grant registration)."**

---

## Return (114(1)) sections and what goes where <a name="114"></a>

| Section | What to enter | Notes / source file |
|---------|---------------|---------------------|
| **Income from Salary** | Gross annual salary (PKR). Foreign-salary worker: total PKR salary credits for the year (from bank statements). | `03`, `05` |
| **Tax Chargeable / Computations** | Click **Calculate**; IRIS applies the year's slab + surcharge (if income > 10M). | `06` |
| **Adjustable Tax / Tax Already Paid** | All WHT already deducted: bank profit, mobile/internet, vehicle, electricity (if any). Each is a credit. | `03`, `06` |
| **Tax Reductions / Credits / Exempt income** | Genuine credits/reductions/exempt income only — don't invent. Pakistan-source salary is **not** exempt. | `05` |
| **Computation / Tax Payable** | Review tax payable/refundable. If payable, pay via PSID before submit. | `06`, `08` |
| **Wealth Statement (116)** | Complete and **balance the reconciliation** (see below). | `04` |
| **Verification / Submit** | Enter PIN to submit; return moves to Completed Tasks. | `03` |

> Where does the **foreign-employer salary** go? **"Income from Salary"** — *not* the Foreign Income tab, and *not* as exempt. See `05` for the full reasoning. The **Foreign Income / Foreign Sources** area is only for genuinely **foreign-source** income; this user's salary is **Pakistan-source**.

---

## Wealth Statement (116) sections <a name="116"></a>

| Section | What to enter | Notes |
|---------|---------------|-------|
| **Assets** | Property, vehicles, bank balances (closing), cash, investments, receivables, household/jewellery — **at cost**, as at 30 June. | `04` |
| **Liabilities** | Loans/mortgages/credit balances outstanding as at 30 June. | `04` |
| **Personal Expenses** | Rent, utilities, fuel/vehicle, travel, education, medical, household, functions/donations, gifts given, taxes/interest paid. | `04` |
| **Reconciliation of Net Assets** | Opening net assets + income + inflows − expenses − outflows = closing net assets. **Must net to zero gap or IRIS blocks submission.** | `04`, `pk_tax.py reconcile` |

Inflows to capture in reconciliation: gifts/loans received, inheritance, **foreign remittances received**, asset-sale proceeds, maturities/winnings. Outflows: gifts/loans given.

---

## e-Payment fields <a name="epay"></a>

| Field | For year's tax payable | For ATL late-filer surcharge |
|-------|------------------------|------------------------------|
| **Payment type / tax head** | Income Tax (annual return) | Income Tax → payment nature **"Misc"**, **Surcharge for ATL (182A)** *(verify label on screen)* |
| **Tax year** | The year being filed | The year being filed |
| **Amount** | The computed tax payable | **Rs. 1,000** (individual) |
| **Output** | **PSID** → pay → **CPR** | **PSID** → pay → **CPR** |

Payment channels: internet/mobile banking (**Bill Payments → FBR/Government**, enter PSID; some apps need a `999999`/1Bill prefix), ATM, Easypaisa/JazzCash, or over the counter. CPR reflects in IRIS, usually within 24 hours. See `08`.

---

## The codes caveat, expanded <a name="codes"></a>

Practitioners online sometimes cite specific IRIS **numeric codes** (for example, codes people associate with foreign income lines, or with Section 154A receipts, or bank **purpose codes** like 9186 for IT services vs. 9471 for family remittance). Treat all such numbers as **informational, not authoritative**:

- **Field/section numeric codes in IRIS** change between tax years and form versions. Navigate by the **label** (e.g., "Income from Salary," "Adjustable Tax," "Reconciliation of Net Assets") and trust the **live screen**.
- **Bank purpose codes** (for FX receipts) are a **State Bank/banking** classification relevant mainly to a *service-exporter* getting receipts coded as IT/ITeS exports — they're a signal of which regime someone is really in (`05`), not something a salaried PKR-paid employee normally manages.
- If the skill ever needs to assert a specific code in output, it should **flag it as "verify on the live form/with your bank"** rather than state it as settled fact.

This keeps the skill robust as FBR updates IRIS year to year.
