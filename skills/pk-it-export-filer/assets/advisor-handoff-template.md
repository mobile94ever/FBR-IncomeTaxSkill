# Advisor handoff template

A one-page brief to fill in and send to a tax advisor for review and **sign-off** before you submit. The goal is to get a professional eye on the four judgment calls that drive this case type (s154A classification, the salary-withholding override, the soft family-support/opening-wealth figure, and the IRIS form/notice handling), plus a clear back-year strategy.

> **Caveat.** This skill is a *preparation aid*, not formal tax or legal advice. This template exists precisely to route the high-stakes and ambiguous calls to a qualified professional. Copy everything below the line into an email or document, replace every `[...]` placeholder, delete the guidance notes in *italics*, and send. Use **generic placeholders only** until you fill it in — never paste this template back to anyone with real CNICs, account numbers, or figures left in from a sample.

Related files for context you may want to attach or reference:
- `references/02-income-classification-154a.md` — the classification reasoning the advisor is confirming.
- `references/06-adjustable-tax-credits.md` — the salary s149 override / employer duplicate.
- `references/07-wealth-statement-and-reconciliation.md` and `assets/wealth-statement-worksheet.md` — the gift/opening-wealth numbers.
- `references/04-iris-form-and-notice.md` and `references/08-attributes-attachments-submission.md` — the form/notice click-paths.
- `references/10-risks-backyears-and-advisor.md` — the back-year decision rule.
- `assets/filing-checklist.md` — the evidence pack to send alongside this brief.

---

# Tax return — advisor review request

**Tax year:** [TY 20XX — year ended 30 June 20XX] · **Prepared:** [DD-MMM-YYYY] · **Target filing date:** [DD-MMM-YYYY]
**Filing basis:** [ ] Voluntary 114(1)  [ ] On FBR notice 114(4)  *(notice details in Section 5)*
**First-time filer?** [ ] Yes  [ ] No  ·  **Net position:** [ ] Refund  [ ] Payable  [ ] Nil

---

## 1. Taxpayer snapshot

| Item | Value |
|---|---|
| Name | [Your Name] |
| CNIC | XXXXX-XXXXXXX-X |
| NTN | [NTN, if registered — else "registering"] |
| Residence status | Resident individual *(confirm: present in Pakistan ≥183 days in the tax year)* |
| Occupation | [e.g. independent IT/ITeS service exporter + salaried employee] |
| Province (services tax) | [Punjab / Sindh / KP / ICT] |
| PSEB-registered? | [ ] Yes  [ ] No  ·  *(drives 0.25% vs 1% s154A rate — verify current FBR position for this TY)* |
| Marital status / dependents | [married / single] · [N] children |
| Prior wealth statement on file? | [ ] Yes (TY ____)  [ ] No — opening wealth reconstructed |

---

## 2. Return summary *(all figures are my preparation estimates — please verify)*

**Income streams (one return, two regimes — not mixed in the computation):**

| Stream | Regime | Gross amount (PKR) | Where in IRIS |
|---|---|---|---|
| Local-employer salary | Normal slab (NTR) | [e.g. 2,000,000] *(example)* | Income from Salary → Pay/Wages |
| Foreign IT/ITeS/software export | s154A FINAL tax @ [1% / 0.25%] | [e.g. 2,400,000] *(example, = GROSS proceeds received in year)* | Business → Other Revenues + Fixed/Final Tax schedule |
| Other (profit on debt, etc., if any) | [normal / final] | [amount] | [head] |

> *Note for advisor:* the export income figure is **gross foreign proceeds credited within the tax year** per bank statements (receipt basis), **not** only the inflows a bank purpose-coded and withheld 154A on. The CPR ledger shows fewer receipts than the bank statement total, so the bank-collected 154A is below the full [1% / 0.25%]; the resulting shortfall nets against over-withheld salary. Please confirm the gross figure is the correct income base.

**Tax and credits (claim only what is on CPR / a s164 certificate):**

| Line | Amount (PKR) | Source |
|---|---|---|
| Normal tax on salary (slab) | [auto] | salary certificate |
| s154A tax @ [1%/0.25%] on export | [auto] | gross proceeds |
| s149 salary WHT credit | [e.g. 250,000] *(example)* | CPR + certificate — **see override note §3.2** |
| s154A bank-collected credit | [e.g. 6,000] *(example)* | CPR / PRCs |
| s236Y foreign-card spend | [amount] | CPR |
| s236 phone / internet | [amount] | s164 certificates |
| s234 vehicle token (INCOME TAX line only) | [amount] | token slip |
| Other adjustable credits | [amount] | [Maloomat / certificate] |
| **Net refund / (payable)** | **[e.g. ~100,000 refund]** *(example)* | computation |

---

## 3. Judgment calls to confirm — please advise

### 3.1 s154A classification of the foreign income
- The foreign-client work is performed **in Pakistan** by me as an **independent service exporter** (services/consulting contract, own invoices, own costs, **no** employee benefits / leave / fixed reporting). I am treating it as **s154A export of IT/ITeS/software services — final tax**, and the income as **Pakistan-source business income** (s101, work done in Pakistan; s154A is a domestic "export from Pakistan" regime).
- **Confirm:** (a) independent-contractor vs employee call is correct (employee of a foreign firm would be normal-slab salary, not 154A); (b) Pakistan-source reasoning is sound, so **no s116A Foreign Income & Assets Statement** is triggered (no genuine foreign-source income; foreign assets below the ~USD 100,000 threshold — *verify current threshold*); (c) the [1% / 0.25%] rate and final-tax conditions (return filed, proceeds repatriated through banking channels per PRCs, s165/sales-tax limbs nil/inapplicable for a solo individual below provincial thresholds) hold for this TY.

### 3.2 Salary-withholding override / employer duplicate
- IRIS [pre-filled / locked] the s149 salary credit at **[true / DOUBLE]** the CPR figure. The employer appears to have filed its s165 withholding statement **[once / twice]**. I am claiming the **TRUE CPR-backed amount** of PKR [____], overriding the pre-fill where editable.
- **Confirm:** claiming the true (lower) amount is correct; that overriding the auto-populated field (with the certificate + CPR as evidence) is the right path; and whether to ask the employer to revise/withdraw the duplicate s165 statement (s165(2A) 60-day self-revision window) — or leave it as a non-blocker.

### 3.3 Family-support / gifts and opening-wealth substantiation *(the softest numbers)*
- Household-running money to [Spouse Name] is booked as **Personal Expense**, not a gift. Genuine gifts (allowance/savings to a named person, support to parents) total PKR [____], split across [N] **named** recipients (each with CNIC) — not one large gift to a single non-filer.
- **Opening wealth** (first return) is reconstructed at PKR [____] from [prior 30-June balances / gift cheques received in TY ____ / asset-purchase papers].
- **Confirm:** the gift figure is anchored to actual bank transfers (not a pure residual); the household-vs-gift split is defensible; the opening-wealth reconstruction is adequate; and the s111 unexplained-assets exposure on any unsubstantiated residual is acceptable. Flag if any gift should be restructured (irrevocable, no clubbing concern).

### 3.4 IRIS form and notice handling
- Filing on **[Task ____ — verify on live form]**. *(On-notice 114(4) individual form often "Task 2113"; individual normal return with a dedicated 154A section often "Task 2176"; the salary-only "Task 2179" would be WRONG here. Numbers drift — verify.)* Export income entered via **Business → Other Revenues → Others** (middle "Final Tax" column) **and** the **Fixed/Final Tax → Export of services u/s 154A** schedule (same gross figure both places, by design — not double taxation). "Option out of PTR" tab left **blank** to stay in the final regime.
- **Confirm:** correct task/form chosen for my facts; the two-place entry mechanism is right; the wealth statement (s116) is embedded in the individual return (not a separate task); and nothing needs attaching on the Attachment tab beyond a one-page export-receipts statement if IRIS demands a Final Accounts (3000) entry.

---

## 4. Refund and ATL *(confirm mechanics)*
- Net **refund** of ~PKR [____] does **not** auto-deposit. I will set a Primary bank account + full IBAN (`PKXXBANK...`) in the IRIS profile and file a **s170 refund application** (Declaration → 170 → tax year) within 2 years.
- If late: budget the certain **s182A** flat ATL surcharge (Individual Rs 1,000 — *verify current amount*) via a PSID; **s182** late-filing penalty likely Rs 0 on a net-refund return (no loss of revenue) — **please confirm**.

---

## 5. Back-year scope

### 5.1 Full FBR inbox — every notice (enumerate all)

| # | Tax year | Section (e.g. 114(4), 176, 122) | Issue date | Due date | Status |
|---|---|---|---|---|---|
| 1 | [TY ____] | [____] | [DD-MMM-YYYY] | [DD-MMM-YYYY] | [open / responded] |
| 2 | [ ] | [ ] | [ ] | [ ] | [ ] |
| … | | | | | |
| | *None — inbox empty* | | | | |

> *Decision rule (advisor to apply):* (a) any year **with a notice** must be addressed (ignoring → ex-parte s121 best-judgment + s182 penalty + s205 surcharge); (b) any year I was **required** to file (taxable income, OR owned a motor vehicle ≥1000cc, OR immovable property above threshold) should be filed voluntarily before a notice — and it anchors the current-year opening wealth; (c) years with no income, no qualifying assets, and no notice may be left (reach-back is time-limited).

### 5.2 Income / asset history mini-questionnaire

| Question | Answer |
|---|---|
| When did you first start earning taxable income (month/year)? | [MMM-YYYY] |
| First year of foreign IT-export receipts? | [TY ____] |
| First year of local salary? | [TY ____] |
| Do/did you own a motor vehicle of engine capacity **≥1000cc**? When acquired? | [ ] No  [ ] Yes — acquired [MMM-YYYY], [cc] |
| Do/did you own immovable property above the filing threshold? When acquired? | [ ] No  [ ] Yes — [MMM-YYYY], [details] |
| When were your bank account(s) opened (each, month/year)? | [Bank A: MMM-YYYY · Bank B: MMM-YYYY] |
| Any prior tax returns filed? Which years? | [ ] None  [ ] TY ____ |
| Source of opening wealth (gifts received / savings / inheritance) and year? | [describe + year — distinguish gift RECEIVED in a prior year (explains opening) from gift GIVEN this year (current outflow)] |

---

## 6. What I'm asking you to deliver
1. **Sign-off** (or red-line corrections) on the four judgment calls in Section 3 and the refund/ATL mechanics in Section 4.
2. A **back-year strategy**: which years to file/respond to, in what order, with deadlines — based on Sections 5.1 and 5.2.
3. Any **additional evidence** I should add to the offline audit-defence file (`assets/filing-checklist.md`) given the audit-selection cluster (first-time filer + large refund + manual withholding override + late filing + export final tax).
4. A go / no-go on **submission timing** (file ASAP to limit s182 reductions; return is revisable under s114(6) within 60 days, so submission is not irreversible).

**Attached:** [salary certificate · CPR ledger · export contract · foreign-receipt PRCs · s164 certificates · opening-wealth pack · gift/transfer bank trail · one-page Pakistan-source memo]

*All figures and field codes above are my preparation estimates; IRIS field/section codes, Task numbers, slab rates, the PSEB-rate sunset, and thresholds drift between form versions and budgets — please verify against the current FBR position for this tax year.*
