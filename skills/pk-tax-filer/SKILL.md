---
name: pk-tax-filer
description: >-
  Comprehensive guide and toolkit for becoming an income tax filer in Pakistan as a salaried individual — registering for an NTN on FBR IRIS, filing the annual return (Form 114(1)) with the mandatory Wealth Statement (Section 116), paying tax via PSID/CPR, and getting onto the Active Taxpayer List (ATL). Use whenever the user mentions becoming a "filer," "non-filer," FBR, IRIS, NTN, income tax return, wealth statement, ATL, Active Taxpayer List, tax filing in Pakistan, Pakistani tax slabs, or asks how their salary (especially from a FOREIGN or remote employer paid into a Pakistani account) is taxed in Pakistan — even if they don't say "filer." Also use it to compute Pakistani salaried income tax for a tax year, check a wealth-statement reconciliation, or resolve whether foreign-employer/remote-work salary is taxed as normal salary versus IT-export income. Defaults to the safe, well-supported salaried treatment and flags where professional advice is warranted.
---

# Becoming an Income Tax Filer in Pakistan (Salaried Individual)

This skill turns the process of becoming a Pakistani tax **filer** into a guided workflow with reference material and a calculator. It is built for a **resident salaried individual** — including the common case of someone working **remotely for a foreign employer** and paid in PKR — but the mechanics apply to salaried filers generally.

## The one thing to get right first

People constantly conflate three separate things. Being a **filer** means **all three**, in order:

1. **Register** → get your NTN on IRIS (for an individual, your CNIC *is* the NTN once activated).
2. **File** → submit one tax year's **return (Form 114(1))** plus the mandatory **Wealth Statement (Section 116)**.
3. **Land on the ATL** (Active Taxpayer List) → this is what legally makes you a "filer."

> **Having an NTN does NOT make you a filer.** Registering only creates your identity. You become a filer only after **filing the relevant year's return** and consequently appearing on the **ATL**. This trap catches many people — make sure the user understands it. Full explanation: `references/01-filer-concepts.md`.

## How to use this skill

The depth lives in ten reference files and a script — **read the relevant reference file before advising on that stage** rather than working from memory, because FBR rules and slabs change and the references hold the current, sourced detail. Pull a file in when its stage is in play:

| When the user is… | Read | 
|---|---|
| Confused about filer vs. NTN vs. ATL, or asking why to become a filer | `references/01-filer-concepts.md` |
| Registering / getting an NTN / setting up IRIS / the Tax Asaan app | `references/02-registration-iris.md` |
| Actually filing the annual return (the IRIS tabs, submission) | `references/03-return-filing.md` |
| Doing the Wealth Statement / stuck on reconciliation | `references/04-wealth-statement.md` |
| Asking how foreign-employer / remote salary is taxed (**the high-stakes call**) | `references/05-foreign-salary-classification.md` |
| Wanting tax rates / slabs / surcharge / a computation | `references/06-tax-rates-slabs.md` |
| Asking about the ATL, deadlines, late-filer surcharge, verification | `references/07-atl-deadlines-surcharge.md` |
| Paying tax or the ATL surcharge (PSID/CPR) | `references/08-payments-psid-cpr.md` |
| Wanting a document checklist, common mistakes, or DIY-vs-consultant | `references/09-checklist-mistakes.md` |
| Asking exactly where something goes in IRIS (field map) | `references/10-field-reference.md` |

**Assets** (give these to the user to fill in): `assets/filing-checklist.md` and `assets/wealth-statement-worksheet.md`.

**Script** (run it; don't do the arithmetic by hand): `scripts/pk_tax.py` — see [Using the calculator](#using-the-calculator).

## The end-to-end workflow

Walk the user through these stages in order. At each, load the reference file above and use the script/assets where noted.

1. **Understand "filer."** Confirm they get the register → file → ATL distinction (`01`).
2. **Register on IRIS.** Prerequisites (SIM in own name, personal email), Form 181, granted registration (`02`).
3. **Pick the tax year.** Named for the 30 June it ends on. TY2025 = Jul 2024–Jun 2025 (the year a first-time filer files in mid-2026); TY2026 = Jul 2025–Jun 2026 (`03`, `06`).
4. **Resolve the income classification** (`05`) — **do this before filling anything in.** For a genuine employee of a foreign company working from Pakistan, the salary is **Pakistan-source, taxed at normal slabs, declared under "Income from Salary."** See the decision box below.
5. **Gather documents.** Use `assets/filing-checklist.md`; pull **FBR Maloomat** to catch all withholding and avoid mismatches (`02`, `09`).
6. **Compute the tax.** Run `pk_tax.py calc` (`06`).
7. **Build & balance the Wealth Statement.** Use `assets/wealth-statement-worksheet.md`, then `pk_tax.py reconcile` until the **gap is zero** — IRIS won't submit otherwise (`04`).
8. **Enter everything in IRIS.** Salary, adjustable withholding, wealth statement (`03`, `10`).
9. **Pay any tax due.** Generate a **PSID**, pay it, let the **CPR** attach (`08`).
10. **Submit** (PIN). Confirm both 114(1) + 116 are in **Completed Tasks** (`03`).
11. **Get on the ATL.** Filing late triggers **both** the **§182(1) late-filing penalty** *and* the **§182A ATL-restoration surcharge** — a late filer typically owes both (these are separate; see `07`). Pay the §182A surcharge via PSID. It is a flat fee by taxpayer category and is **date-keyed** — Individual Rs. 1,000 through 30 June 2026, raised by the Finance Act 2026 to Individual Rs. 25,000 from 1 July 2026 (AOP/Company differ) — so don't treat any single number as permanent; verify the figure that applies on the date you pay (`07`, `08`).
12. **Verify.** SMS `ATL <CNIC>` to **9966** (`07`). They're now a filer.

## The critical decision: how is foreign-employer / remote salary taxed?

This is the highest-stakes question in the whole filing and the most common place to go wrong. **Always read `references/05-foreign-salary-classification.md` before advising on it.** In short:

> **Default (well-supported):** A resident individual who is a genuine **employee** of a foreign (e.g., German) company, **doing the work from Pakistan** and **paid in PKR**, earns **Pakistan-source salary** under Section 101 — taxed at **normal salaried slab rates**, declared under **"Income from Salary."** Section 102's foreign-salary exemption does **not** apply (the work is exercised in Pakistan and no foreign tax was withheld). The 0.25%/1% **IT-export final-tax regime (Section 154A) is for independent service-exporters/freelancers, not employees**, so it does **not** legally apply to a genuine employee.
>
> **Where it could differ:** If the relationship is genuinely **independent service provision** (invoices under a services/consultancy contract, own costs, no employee benefits), the IT-export regime *might* apply — far cheaper — but it needs **PSEB registration** (for 0.25%), correct **bank purpose coding**, and proper **repatriation**, and using it while really an employee is a **reclassification risk** with penalties. If the person is genuinely an **independent IT / software / IT-enabled service-EXPORTER (not an employee)**, use the dedicated **`pk-it-export-filer`** skill — it is built for the §154A final-tax filing (1% non-PSEB / 0.25% PSEB) and routinely handles salary + export on one return (Business → Other Revenues + the Fixed/Final Tax schedule, combined return incl. 114(4) on-notice, refund, PSEB). This skill remains the default for genuine salaried employment — only hand off once the independent service-export branch is genuinely established.
>
> **Because this one decision can change the tax by an order of magnitude and the audit exposure, tell the user to confirm classification with a qualified tax advisor if there's any doubt.** Default them to the safe salaried treatment.

A key practical consequence (`06`): a foreign employer does **not** run Pakistani payroll withholding, so unlike a domestic employee, the **full slab tax typically falls due at filing** via PSID. The user should budget for this — three years of unwithheld salary means a real lump-sum bill on the first on-time filing.

## Using the calculator

`scripts/pk_tax.py` is a dependency-free Python CLI (Python 3). Prefer it over manual slab arithmetic — it implements the TY2025 and TY2026 tables exactly and is data-driven so new years can be added.

```bash
# Compute slab tax + surcharge; optionally net off withholding
python pk_tax.py calc --year 2025 --income 6000000 --withholding 50000
python pk_tax.py calc --year 2026 --income 12000000

# Check the wealth-statement reconciliation (gap must be 0)
python pk_tax.py reconcile --opening 3000000 --income 6000000 \
    --expenses 2400000 --inflows 500000 --closing 7100000

# Multiple inflows/outflows are space-separated lists
python pk_tax.py reconcile --opening 3000000 --income 6000000 \
    --expenses 2400000 --inflows 300000 200000 --outflows 100000 --closing 7000000

# List supported tax years and their parameters
python pk_tax.py years
```

`calc` prints slab tax, surcharge (only if taxable income exceeds Rs. 10 million), gross tax, and tax payable/refundable after withholding. `reconcile` prints the expected vs. declared closing net assets, the gap, and — if it doesn't balance — which direction it's off and the likely missing item. Exit code 0 = reconciled, 1 = not reconciled.

## Cross-cutting principles to apply

- **Read the reference file for the stage before advising** — don't rely on memory for slabs, fees, deadlines, or section numbers; they change and the references carry the sourced current position.
- **Default to the safe salaried treatment** on the foreign-salary question, and **surface the consult-an-advisor caveat** rather than quietly adopting the risky cheaper position.
- **The wealth reconciliation must net to zero** or IRIS blocks submission — validate with the script before the user touches the form, and never plug a gap with fake cash.
- **Don't assert IRIS numeric field codes or bank purpose codes as settled fact** — navigate by stable field labels and tell the user to verify any specific code on the live form / with their bank (`10`).
- **Don't hard-code the deadline** — FBR extends it most years; check the current notification for the tax year in question (`07`).
- **Don't hard-code the §182A ATL-restoration surcharge** — it is a Finance-Act fee that changes (Individual Rs. 1,000 → Rs. 25,000 from 1 July 2026); verify the current amount for the date you actually pay (`07`).
- **Location is irrelevant to the process** — IRIS is federal and identical nationwide; being in Islamabad, Karachi, or elsewhere changes only which RTO nominally holds the file, not the steps, forms, slabs, or deadlines.
- **This skill is procedural guidance, not legal/tax advice.** For genuinely ambiguous or high-value situations (especially the employee-vs-service-exporter classification, foreign assets, or an FBR notice), recommend a qualified tax advisor.
