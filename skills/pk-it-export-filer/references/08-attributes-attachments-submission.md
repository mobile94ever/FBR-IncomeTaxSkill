# 08 — Attributes, Attachments & Submitting

> **Stage 9 of the workflow.** By now the income heads, the §154A Fixed/Final-Tax schedule, the adjustable-tax credits, and the Wealth Statement are all entered. This file closes the return: set the **Attribute** tab correctly, understand what the **Attachment** tab actually accepts (usually nothing for this case), run the **pre-submit checklist**, then **verify with your PIN** and confirm both the **114 return** and the **116 Wealth Statement** landed in Completed Tasks.
>
> This is preparation guidance, not formal tax or legal advice. For a first-time, large-refund, on-notice return, get an advisor's sign-off **before** you hit Verify — see `10-risks-backyears-and-advisor.md`.

## Table of contents
- [Where these tabs sit](#where)
- [The Attribute tab](#attribute)
- [The Attachment tab reality](#attachment)
- [The offline audit-defence file](#offline)
- [Pre-submit checklist](#checklist)
- [Submitting: Verification + PIN](#submit)
- [Confirming both 114 and 116 completed](#confirm)
- [After you submit](#after)

---

## Where these tabs sit <a name="where"></a>

On the individual return, the **tabs run across the top** of the form (not the left-nav, which holds the income/data screens):

> **Data · Amortization · Depreciation · Minimum Tax · Option out of PTR · Payment · Attachment · Attribute · Verification**

You worked the **Data** tab through references `05`–`07`. The last three you touch in this file are **Attribute**, **Attachment**, and **Verification**.

> **Leave the "Option out of PTR" tab BLANK.** PTR = Presumptive/Final Tax Regime. Doing nothing keeps your §154A export receipts in the **final-tax regime** (the whole point). Opting out is the *affirmative* action that would drag the export income into normal slab tax — never touch it unless an advisor has a specific reason. (Tab labels and any Task numbers drift between form versions — verify on the live form.)

---

## The Attribute tab <a name="attribute"></a>

The Attribute tab is a small set of classification flags that tune which schedules and rates IRIS applies. For this case type, set only what is true and **leave the special-rate lines blank** — populating a line you don't need can pull in a wrong rate or an unexpected validation.

### Set these

| Attribute (stable label) | What to enter | Why |
|---|---|---|
| **Business Sector – 1** | **Exporter – Information Technology** | Your §154A export income is declared under the **Business** head (*Other Revenues*, see `05-entering-income-and-final-tax.md`), so IRIS expects a business sector. "Exporter – Information Technology" is the correct match for IT/ITeS/software export. |
| **Residence Status** | **Resident** | A resident individual (≥183 days in Pakistan in the tax year, or the other statutory tests). This is what keeps the filing on the normal resident basis and is consistent with the Pakistan-source reasoning in `02-income-classification-154a.md`. (Confirm your day-count for the year.) |
| **No. of children** | The count you'll claim **educational-fee** relief / disclosure for | Only if relevant. Ties to the educational-expense line on the Wealth Statement (`07`). |

### Leave these BLANK (and why)

These exist for situations that **do not apply** to a salary-plus-§154A-export individual. Filling one in either invites a query or mis-rates your income:

- **ADDT / special-rate lines** — dividend, royalty, fee/payments to a non-resident, profit-on-debt at special rates. These are for income you don't have. Your bank *profit on debt* (if any) goes through **Adjustable Tax §151** in `06-adjustable-tax-credits.md`, **not** here.
- **Average Tax for Termination Benefits — §12(6)** — only for a golden-handshake / termination payment taxed at the average-rate option. Not your case.
- **Relevant Tax for Salary Arrears — §12(7)** — only when you elect to tax prior-year salary arrears at the earlier year's rate. Not your case unless you genuinely received back-pay and choose this.
- **Women-owned-startup reduction — Clause 19 (Part III, 2nd Sch.)** — a specific reduction for an eligible women-owned startup. Don't claim unless you qualify and an advisor confirms.
- **License class — §236J** (dealers/wholesalers/distributors advance tax) — irrelevant to a service exporter.

> Each of these is **(verify the line label and applicability on the live form)** — Attribute lines are renamed and reshuffled across form versions. The principle is stable: **declare residence + the IT-exporter sector; leave the special-regime lines empty.**

---

## The Attachment tab reality <a name="attachment"></a>

**The Attachment tab is NOT a general document-upload area.** First-time filers expect to upload their salary certificate, contract, bank statements, and PRCs here. **You cannot** — and you usually shouldn't need to.

The tab exposes only a **fixed set of attachment categories**, each tied to a specific income/computation situation:

- **Business financial statements** — Manufacturing/Trading & Profit-and-Loss account (code **~9230**) and **Final Accounts** (code **~3000**).
- **Capital-asset / §7E / exemption evidence** — a band of codes roughly **501–515** (e.g., immovable-property / capital-asset value statements, 7E workings, exemption certificates).

(Codes shown are **informational and drift between form versions — verify on the live form.** Navigate by the category label, not the number.)

### What a §154A final-tax filer attaches here: usually **nothing**

If your return is **salary (normal tax) + §154A export (final tax)** with **no normal-tax business profit**, none of the exposed categories apply — there's **no P&L to file** (the export income is final-tax, declared as gross receipts, with no normal-tax expense schedule), and no capital-asset/7E event. **Leave the Attachment tab empty.** That is correct and expected; an empty Attachment tab does not block submission.

### The one-page Final-Accounts fallback

Because you populated a **Business** head (*Other Revenues*), some form versions/validations **demand a Final Accounts (code ~3000) attachment** before they'll let you submit, even though your business activity is purely final-tax export. If — and only if — IRIS blocks you with that demand:

> Attach a **simple one-page "Statement of Export Receipts"**: a heading with the tax year; a one-line note that the income is **export of IT/ITeS/software services under §154A, taxed as final tax**; the **gross foreign proceeds received in the year** (the same figure on *Other Revenues* and the Fixed/Final-Tax §154A line); a line that there are **no normal-tax business expenses claimed** (final-tax regime); and a closing line that proceeds were **realized through banking channels (PRCs on file)**. Use **generic round example figures** only as a template — e.g. *"Export proceeds received: PKR 2,400,000; §154A final tax @1%: PKR 24,000; no normal-tax deductions claimed."* Fill in your real figure.

Keep it minimal and consistent with the numbers already in the form. Do **not** invent expenses to build a fake P&L.

---

## The offline audit-defence file <a name="offline"></a>

Because there is **no IRIS slot to pre-attach your evidence** on this form, keep a single **offline audit-defence file** ready to produce **only on an FBR query** (a §177 audit notice or a §111/clarification request). Assemble it once, now, while the documents are in hand:

- **Salary certificate** + the **CPR / Payment-Details ledger** (proves the §149 withholding you claimed — see `06-adjustable-tax-credits.md`).
- The **foreign-services contract** (the classification anchor — see `02-income-classification-154a.md`).
- **All foreign-receipt records** + **PRCs** (Proceeds Realization Certificates, one per receipt) showing banking-channel realization and each receipt's purpose code.
- **Every §164 / withholding certificate** behind a credit you claimed (telco §236, internet §236, vehicle-token income-tax line §234, §236Y card tax).
- The **opening-wealth pack** (gift cheques received, asset-purchase papers, prior 30-June balances) — see `07-wealth-statement-and-reconciliation.md`.
- The **gift / family-support bank trail** (the actual transfers behind that line).
- A **one-page Pakistan-source memo** (why this is §101 Pakistan-source business income under the domestic §154A export regime, so **no §116A** Foreign Income & Assets Statement is triggered).

The `assets/advisor-handoff-template.md` brief and `assets/filing-checklist.md` map to exactly this set. Having it pre-built means any §177 query is answered in **one response**, which materially lowers your audit pain.

---

## Pre-submit checklist <a name="checklist"></a>

Run every line **before** opening the Verification tab. Use `scripts/pk_export_tax.py` (`reconcile` mode) to re-check the wealth gap and the net tax position one last time.

- [ ] **Wealth reconciliation = 0.** The **Unreconciled Amount** on *Reconciliation of Net Assets* is **exactly zero** — IRIS blocks submission otherwise (`07`). Never plug it with fake cash.
- [ ] **Reconciliation tax figure matches the return.** The "income tax paid/deducted during the year" you put under *Adjustments in Outflows* equals the **total withholding claimed** on the return. If you changed any credit (e.g., the de-doubled §149), update **both** places.
- [ ] **No unintended Tax Payable.** Open *Tax Chargeable/Payments → Computations* and recalculate. A small §154A **shortfall** (banks under-withheld on uncoded inflows — see `05`) is **expected** and normally **nets into your overall refund**; you don't pay it separately. But confirm there's **no surprise normal-tax payable** from a mis-entry (e.g., export income accidentally placed in the *normal-tax* column, or salary §149 over/under-claimed).
- [ ] **Export income is in the FINAL column, not normal.** *Other Revenues → Others* gross proceeds sit in **"Amount Exempt / Subject to Fixed/Final Tax"**, with **0** under normal tax; the **§154A line** in the Fixed/Final schedule carries the same gross figure with the **1% (or 0.25% PSEB)** computed and the **bank-withheld** amount entered (`05`).
- [ ] **"Option out of PTR" tab is blank** (you're staying in final tax).
- [ ] **Credits are all substantiated.** Every adjustable-tax credit ties to a CPR deposit or a §164 certificate; any auto-populated phone number you don't own is **removed** (`06`).
- [ ] **§149 not doubled.** The salary credit equals the **true CPR amount**, not an employer's duplicated pre-fill (`06`).
- [ ] **Attribute tab set** (Resident; Exporter – Information Technology; children if relevant) and the special-rate lines left blank.
- [ ] **Attachment tab** empty — or the one-page export-receipts Final-Accounts statement attached **only if** IRIS demanded it.
- [ ] **Correct tax year** selected, and the right form (the on-notice individual form — commonly "Task 2113" — when filing on a 114(4) notice; **not** the salary-only form — verify the live Task number; see `04-iris-form-and-notice.md`).
- [ ] **Refund bank details set.** A **Primary** bank account with full **IBAN** is in your IRIS profile so the later §170 refund claim can pay out (`09-refund-atl-and-aftermath.md`).
- [ ] **Advisor sign-off** obtained for the high-stakes calls (classification, the soft gift/opening-wealth figures, the large refund, any back-year/notice) — `10-risks-backyears-and-advisor.md`.

---

## Submitting: Verification + PIN <a name="submit"></a>

1. Open the **Verification** tab.
2. The verification block shows the **filer's particulars** (name, CNIC — format **XXXXX-XXXXXXX-X** — capacity "Self"). Confirm they're correct.
3. Enter your **IRIS PIN** (the 4–6 digit PIN set during registration, **not** your login password). If you've forgotten it, reset it from your IRIS profile / *Registration* menu before filing.
4. Click **Verify / Submit**.

> **The Wealth Statement is submitted together with the return** — it is **embedded in the individual return**, not a separate task you file on its own. One PIN-verification submits both the **114** declaration and the **116** Wealth Statement.

If IRIS rejects the submission, it almost always names the reason — a **non-zero reconciliation**, a **mandatory Final-Accounts attachment**, or a **missing required field**. Fix the named item and re-verify. A blocked submission has **not** filed anything.

---

## Confirming both 114 and 116 completed <a name="confirm"></a>

After a successful Verify:

- Open **Completed Tasks** (a.k.a. *Completed Task* / outbox).
- You should see the **114 return for the tax year** listed as completed. **If you filed on a 114(4) notice, the originating notice also moves to closed/completed** — confirm the notice no longer sits open in your Inbox/Draft.
- **Don't hunt for a separate "116 Wealth Statement" task** — there isn't one. The wealth statement is **inside** the individual return; its completion is implied by the completed 114. (You can open the filed return PDF and confirm the §116 section is populated and reconciled.)

> **Download and save the filed return PDF** (the acknowledged/verified copy with the submission timestamp and barcode). Store it in the offline audit-defence file. This PDF is your proof of filing for the date — it matters for the §182/§182A timing discussion in `09`.

---

## After you submit <a name="after"></a>

You're done with the form, but **filing ≠ refund ≠ ATL**:

- **Get on the ATL** — a late filer pays the flat **§182A surcharge** (Individual **Rs 1,000** — *verify the current amount*) to be added; the ATL updates **every Monday**. **An NTN alone is not "being a filer."**
- **Claim the refund** — it does **not** auto-deposit; file a **§170** refund application within the time limit, with your **Primary IBAN** set.
- All of this — surcharge/PSID, ATL verification, and the §170 refund — is in **`09-refund-atl-and-aftermath.md`**.
- A filed return is **revisable under §114(6)** (within 60 days voluntarily, or with Commissioner approval), so a submission is **not irreversible** — but aim to get it right the first time.

> Reminder: rates, codes, Task numbers, deadlines, the §182A amount, and the PSEB 0.25% sunset all drift — **confirm the current FBR position for your tax year**, and for any ambiguous or high-stakes call, get a qualified advisor's sign-off. This skill complements professional advice; it does not replace it.
