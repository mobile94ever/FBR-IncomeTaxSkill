# 11 - IRIS field & code reference

A single consolidated **navigation + field/label/code map** for this case type (resident
individual with **section 154A IT/ITeS/software-export** final tax, usually **+ local
salary**, often on a **114(4)** notice, with the mandatory **section 116 Wealth
Statement**). Use it as a lookup while you work the other reference files - it does not
re-explain the *why*; it tells you **where each box lives and what to put in it**.

> **READ THIS FIRST - the live form governs, not these codes.** IRIS numeric
> field/section CODES, **Task numbers**, **collection/payment codes**, rates, slabs, and
> screen layouts **drift between form versions and tax years**. Every code in this file
> is a **convenience hint sitting next to the stable field LABEL**. Navigate by the
> **LABEL** you see on screen; treat the code as a clue to confirm you are on the right
> line. Every number is marked **(verify on live form)** - re-check it for *your* tax
> year before relying on it.
>
> Standing caveat: this is preparation guidance, **not** formal tax or legal advice. For
> the classification call, a large refund, any FBR notice, or a soft wealth-statement
> figure, get a qualified advisor's sign-off before you submit.

---

## 0. How to read these tables

- **Label** = what is printed on the IRIS screen. This is the stable anchor.
- **Code (hint)** = the numeric code IRIS attaches; **(verify on live form)** always.
- **Where / column** = the screen and, where it matters, **which of the three amount
  columns** the figure goes in. Putting a figure in the wrong column is the single most
  common filing error in this case type (see `05-entering-income-and-final-tax.md`).
- "auto" = IRIS computes/rolls it up; do **not** type into it.

The three Business / income-statement columns you will meet repeatedly:

| Column (left to right) | Meaning | This case type uses it for |
|---|---|---|
| **Amount Subject to Normal Tax** | goes into the slab table | **salary** only |
| **Amount Exempt from Tax / Subject to Fixed / Final Tax** (middle) | excluded from slabs | **s154A export gross proceeds** |
| **Total** | auto-sum of the row | (auto) |

---

## 1. Top-level navigation (tabs + left-nav)

**Form tabs (top of the return):**

| Tab | What it is for in this case type |
|---|---|
| **Data** | All income, tax, credits and the Wealth Statement live here (left-nav below). |
| **Amortization** / **Depreciation** | Not used by a pure s154A final-tax filer (no normal-tax business profit). |
| **Minimum Tax** | s154A is **final**, not minimum, for this case type - normally nothing here (verify on live form). |
| **Option out of PTR** | **Leave BLANK** to stay in the s154A final regime. Opting out is the affirmative action that pushes export into normal tax - do **not** touch it. See `05`. |
| **Payment** | Only if you choose to pay a balance/shortfall via PSID/CPR (usually unnecessary - the return nets to a refund). |
| **Attachment** | NOT a general upload area - see section 8. |
| **Attribute** | Sector, residence, children, special-rate flags - see section 7. |
| **Verification** | Enter PIN to submit - see `08-attributes-attachments-submission.md`. |

**Left-nav under the Data tab** (the spine of the return):

- **Employment** -> Salary
- **Property**
- **Business** -> Manufacturing / Trading; **Other Revenues**; Expenses; Adjustments;
  Business Assets; 7F (super tax)
- **Capital Gain**
- **Other Sources**
- **Foreign Sources / Agriculture**
- **Tax Chargeable / Payments** -> Deductible Allowances; Tax Chargeable; Tax
  Reductions; Tax Credits; Capital Assets; **Adjustable Tax**; **Fixed / Final Tax**;
  Minimum Tax; Average Tax; **Computations**
- **116 - Wealth Statement** -> Personal Expenses; Personal Assets / Liabilities;
  **Reconciliation of Net Assets**

> **Form / Task reminder.** On a **114(4) on-notice** individual form (commonly "Task
> **2113**" - **verify on live form**) there is **no dedicated 154A income line**, so
> export income goes under **Business > Other Revenues**; the Fixed/Final Tax schedule
> and the s116 Wealth Statement are still present and embedded. A voluntary
> individual-normal form (commonly "Task **2176**" - **verify**) may carry a dedicated
> 154A line. A salary-only form (commonly "Task **2179**" - **verify**) is the **wrong**
> form when there is export income. Task numbers drift - confirm on the live form. See
> `04-iris-form-and-notice.md`.

---

## 2. Income from Salary (normal-tax stream)

Left-nav: **Data > Employment > Salary**.

| Label | Code (hint) | Where / column | What goes in |
|---|---|---|---|
| Salary (head total) | **1000** | Salary head | **auto-sum** - do not type |
| Pay, Wages or Other Remuneration (incl. Arrears) | **1009** | **Amount Subject to Normal Tax** | total salary from the salary certificate / s149 statement |

> The salary tax **withheld** by the employer is **not** entered here - it is an
> **adjustable-tax credit** (s149, section 4). Watch the **double pre-fill** gotcha:
> claim the **CPR-true** amount, never a doubled figure. See `06-adjustable-tax-credits.md`.

All codes **(verify on live form)**.

---

## 3. Business > Other Revenues (s154A export INCOME side)

Left-nav: **Data > Business > Other Revenues**. This records *how much you earned*; it
does **not** compute the tax (that is section 5 below).

| Label | Code (hint) | Where / column | What goes in |
|---|---|---|---|
| Other Revenues (head total) | **3129** | head | **auto-sum** - do not type |
| Others | **3128** | **MIDDLE col: "Amount Exempt / Subject to Fixed / Final Tax"** | **full GROSS export proceeds received in the tax year** |
| Others | **3128** | **Amount Subject to Normal Tax** | **0** |

> **Critical.** The income figure is the **GROSS sum of ALL foreign receipts credited in
> the year (receipt basis, 1 Jul - 30 Jun)** - **not** only the receipts a bank withheld
> 154A on. Putting it in the **middle (final-tax) column** keeps export **out of the slab
> table**. If it lands in the Normal Tax column, IRIS piles it on top of salary and taxes
> it at slab rates - wrong. See `05-entering-income-and-final-tax.md` and use
> `scripts/pk_export_tax.py` to total the receipts.

Codes 3129 / 3128 are **hints (verify on live form)** - the live "Others" line under
Other Revenues is the anchor.

---

## 4. Adjustable Tax schedule (withholding credits)

Left-nav: **Data > Tax Chargeable / Payments > Adjustable Tax**. Claim **only** what is
on FBR record (a CPR deposit) or a **s164 certificate**. Pull **Maloomat / Taxpayer
Profile** to catch everything and to verify ownership.

| Label | Code (hint) | Notes for this case type |
|---|---|---|
| Salary u/s 149 | **64020004** | Per **CPR deposits** + salary certificate. **GOTCHA:** IRIS may pre-fill at **DOUBLE** the true figure if the employer filed its withholding statement twice. Claim the **CPR-true** amount; override the field if editable (a "tax deductions are auto-populated..." prompt appears -> **Yes**; certificate + CPR are the evidence). See `06`. |
| Persons remitting amount abroad through credit/debit/prepaid cards u/s 236Y | **64151905** | Tax on foreign-currency card spend (~10% - **verify**). Often **not** auto-filled - enter taxable value + tax from the CPR ledger. |
| Cellphone / telephone bill u/s 236(1)(a) | **64150002** | Often **auto-populated** from telco data, one sub-line per number. **VERIFY each number is yours** (PTA: SMS your CNIC without dashes to **668** for all SIMs on the CNIC). **REMOVE** any number you do not own. Tie each to its s164 certificate. |
| Internet bill u/s 236(1)(d) | **64150005** | Usually **NOT** in the CPR (private ISP) - enter from the **s164 certificate**. Most-queried credit; keep the certificate. |
| Private Vehicle Tax u/s 234 | **64130003** | Claim **ONLY** the "INCOME TAX" line of the token-tax slip. Motor-vehicle tax / professional tax / penalty on the slip are **not** income tax (they are personal expenses - see section 6). |
| Profit on Debt u/s 151 | (verify on live form) | Bank profit WHT (~15% - **verify**) - claim if you had bank profit and it was deducted. A commonly missed credit. |
| Cash Withdrawal u/s 231AB | (verify on live form) | 0.6% for non-ATL (**verify**) - claim only the actual deduction. A commonly missed credit. |

> Rule of thumb: the higher non-filer rates are only a **prompt to look** - the credit
> you claim is **whatever was actually deducted** per CPR / certificate. Never claim an
> unsubstantiated credit. Codes **(verify on live form)**.

---

## 5. Fixed / Final Tax schedule (s154A export TAX side)

Left-nav: **Data > Tax Chargeable / Payments > Fixed / Final Tax**. Pick the line
matching your **PSEB** status:

| Label (verify on live form) | Code (hint) | Rate |
|---|---|---|
| Export of services u/s 154A @ 1% | **64060285** | **1%** (not PSEB-registered) |
| Export of IT / ITeS Services u/s 154A @ 0.25% | **64060290** | **0.25%** (PSEB-registered) |

On the chosen line:

| Field | What goes in |
|---|---|
| **Receipts / Value** | the **GROSS** export proceeds - the **same** figure as Other Revenues "Others" (section 3) |
| **Tax Chargeable** | **auto** at 1% / 0.25% - do not override |
| **Tax Collected / Deducted** | what the **banks actually withheld** per the **CPR ledger** |

**Context code - CPR side:** the bank's 154A deductions appear in the CPR / "Payment
Details" ledger under **collection code 64070201**, CPRs labelled **"Export of Services
u/s 154A"** *(verify on live form)*. This is the figure you total into "Tax Collected /
Deducted" above.

> The **same gross figure appears in Other Revenues AND here** by design - it is counted
> once for disclosure (final-tax column, excluded from slabs) and taxed once at the final
> rate. **Not** double taxation. Because banks under-deduct, "Tax Chargeable" often
> exceeds "Tax Collected" -> a small **shortfall** the over-withheld salary normally
> absorbs into a refund. **Leave the "Option out of PTR" tab BLANK** to stay final. Full
> mechanics in `05-entering-income-and-final-tax.md`. PSEB 0.25% rate has a legislated
> **sunset that has moved more than once** (Budget 2026-27 cited an extension to ~30 Jun
> 2029) - **re-verify the current sunset and live rate for your tax year**.

---

## 6. Computation lines (Tax Chargeable / Payments > Computations)

Press **Calculate**, then read these. All values **auto** unless noted; all codes
**(verify on live form)**.

| Label | Code (hint) | What it should be for this case type |
|---|---|---|
| Total Income | **9000** | salary (normal) **+** export (final) - shown as distinct portions |
| Taxable Income | **9100** | **salary only** - export must **not** be inside this |
| Tax Chargeable | **9200** | slab tax on salary **+** 154A final tax (two components) |
| Normal Income Tax | **920000** | slab tax on the salary portion |
| Final / Fixed Tax | **920100** | 154A tax (1% / 0.25% of gross export) |
| Total Tax Withheld / Paid | **9201** | s149 (CPR-true) + 154A bank deduction + every other claimed credit |
| Refundable / Admitted | **9210** | Tax Chargeable - withholding; for this case type usually a **net refund** |

> Sanity check: if export proceeds appear inside **Taxable Income (9100)**, you put them
> in the wrong column in section 3 - go fix it. The refund does **not** auto-deposit; set
> a Primary IBAN and file a **Section 170** application - see `09-refund-atl-and-aftermath.md`.

---

## 7. Wealth Statement - assets, expenses, reconciliation (section 116)

### 7a. Personal Assets (at COST, as at 30 June)

Left-nav: **Data > 116 - Wealth Statement > Personal Assets / Liabilities**.

| Label | Code (hint) | Notes |
|---|---|---|
| Investment (Non-Business) (Account / ... / Deposit / ...) | **7006** | Bank balances. The **"+"** adds each account (IBAN/IBFT + a "Contents" descriptor, e.g. "Bank Account, Current Account, [your bank]"); branch not needed (IBAN encodes it). Use the account/IBAN valid **at the snapshot date**. |
| Motor Vehicle (Non-Business) | **7008** | at **cost** |
| Cash (Non-Business) | **7012** | cash in hand + mobile wallets |
| Net Assets Current Year | **703001** | **auto** from the assets total |

> **Exclude:** a spouse's own gold/jewellery (her separate property); appliances already
> **expensed** (no double-count); the income-tax **refund receivable** (recognise when
> received); assets in others' names (unless you parked your own asset there). See
> `07-wealth-statement-and-reconciliation.md` and `assets/wealth-statement-worksheet.md`.

### 7b. Personal Expenses

Left-nav: **Data > 116 - Wealth Statement > Personal Expenses**. Total **7089** (auto).
Estimates are acceptable; the **TOTAL** is what matters; do **not** double-count amounts
already claimed as adjustable-tax credits.

| Label | Code (hint) | What maps here |
|---|---|---|
| Rent | 7051 | |
| Rates / Taxes / Cess | 7052 | **vehicle motor-tax + professional tax + any token penalty** from the slip (the non-income-tax lines) |
| Vehicle Running / Maintenance | 7055 | fuel, repairs |
| Travelling | 7056 | |
| Electricity | 7058 | **nil** if net-metering bill is negative |
| Water | 7059 | **nil** if own boring |
| Gas | 7060 | |
| Telephone | 7061 | mobile + internet **service** charges, **EXCLUDING the tax already claimed as a credit** |
| Asset Insurance / Security | 7066 | |
| Medical | 7070 | |
| Educational | 7071 | |
| Club | 7072 | |
| Functions / Gatherings | 7073 | |
| Donation / Zakat / Profit on Debt / Life Insurance | 7076 | |
| Other Personal / Household Expenses | 7087 | **catch-all**: groceries, dining, subscriptions, appliances, misc (IRIS has no "groceries" line) |
| Contribution by Family Members (received) | 7088 | reduces net personal expense |
| **Personal Expenses (total)** | **7089** | **auto** |

### 7c. Reconciliation of Net Assets

Left-nav: **Data > 116 - Wealth Statement > Reconciliation of Net Assets**. The
**Unreconciled Amount MUST be 0** or IRIS blocks submission.

| Label | Code (hint) | What goes in |
|---|---|---|
| Net Assets Current Year | **703001** | **auto** (from 7a) |
| Net Assets Previous Year | **703002** | **enter the OPENING** net assets (reconstructed on a first return) |
| Increase / Decrease in Assets | **703003** | **auto** (703001 - 703002) |
| Inflows (total) | **7049** | **auto** sum of the lines below |
| -- Income subject to Normal Tax | **7031** | the salary figure |
| -- Income subject to Final / Fixed Tax | **7033** | **ENTER the export income here** - often **NOT** auto-filled |
| -- (remittance / inheritance / gift received) | (verify on live form) | only if genuinely received this year |
| Outflows (total) | **7099** | **auto** sum of the lines below |
| -- Personal Expenses | **7089** | **auto** (from 7b) |
| -- Adjustments in Outflows | **7098** | put **INCOME TAX PAID** here, labelled "income tax paid/deducted during the year" = the return's **total withholding** (no dedicated line exists) |
| -- Gift (given) | **7091** | requires a **recipient CNIC**; only genuine gifts given as someone else's own |
| **Unreconciled Amount** | **703000** | **MUST = 0** |

> The reconciliation's income-tax figure (7098) **must match** the return's claimed
> withholding - keep them consistent if you change a credit. **Family support / gifts** is
> the **softest** number: household-running money to a spouse is a **Personal Expense**
> (7087), **not** a gift; only money given as someone's own (allowance, support to
> parents) is a **Gift** (7091, needs their CNIC). **Anchor to actual bank transfers**;
> avoid one huge gift to a single non-filer (audit flag). Full method:
> `07-wealth-statement-and-reconciliation.md` + `assets/wealth-statement-worksheet.md`;
> validate the gap with `scripts/pk_export_tax.py` (reconcile mode).

---

## 8. Attribute tab

| Field | Set to |
|---|---|
| **Business Sector-1** | **"Exporter - Information Technology"** (export income is declared under Business) |
| **Residence Status** | **Resident** |
| No. of children | for the educational-fee field, if applicable |
| **Leave BLANK** | ADDT special-rate lines (dividend / royalty / payments / profit-on-debt to **non-resident**); Average Tax for Termination Benefits 12(6); Relevant Tax for Salary Arrears 12(7); women-owned-startup reduction u/c 19; License class u/s 236J |

See `08-attributes-attachments-submission.md`.

---

## 9. Attachment tab (what it actually accepts)

The Attachment tab is **NOT a general document-upload area**. It exposes only specific
categories - codes **(verify on live form)**:

| Category | Code (hint) | Relevance to this case type |
|---|---|---|
| Manufacturing / Trading P&L | ~9230 | n/a (no normal-tax business profit) |
| Final Accounts | ~3000 | usually nothing; **only if** IRIS demands it because a Business head is populated, attach a simple **one-page export-receipts statement** |
| Capital-asset / 7E / exemption evidence | ~501-515 | only if you have such an item |

> A pure s154A final-tax filer with no normal-tax business profit usually attaches
> **NOTHING** here. Keep the **salary certificate, s164 certificates, CPR ledger, the
> export contract, and PRCs** in an **OFFLINE audit-defence file** (produced only on an
> FBR query) - there is no IRIS slot to pre-attach them on this form. See
> `08-attributes-attachments-submission.md` and `10-risks-backyears-and-advisor.md`.

---

## 10. One-screen recap of where each number lives

| The number | Goes on | Column / field |
|---|---|---|
| Salary income | Salary > Pay/Wages (1009) | Amount Subject to Normal Tax |
| Salary tax withheld | Adjustable Tax > s149 (64020004) | Tax Collected (**CPR-true**, not doubled) |
| Export GROSS proceeds | Business > Other Revenues > Others (3128) | **middle** Final-Tax column; **0** in Normal |
| Export GROSS proceeds (again) | Fixed/Final > 154A line (64060285 / 64060290) | Receipts / Value |
| Export tax withheld by banks | same Fixed/Final line | Tax Collected / Deducted (CPR code 64070201) |
| Other credits | Adjustable Tax (s236Y 64151905, phone 64150002, internet 64150005, vehicle 64130003, s151, s231AB) | Tax Collected (only what was deducted) |
| Bank balances / vehicle / cash | Wealth > Personal Assets (7006 / 7008 / 7012) | at cost, 30 June |
| Export income (reconciliation) | Reconciliation > Final/Fixed inflow (7033) | enter manually (often not auto) |
| Total income tax paid | Reconciliation > Adjustments in Outflows (7098) | = return total withholding |
| Stay in final regime | **Option out of PTR** tab | **leave BLANK** |

**Every code on this page is a hint - confirm the live LABEL and re-verify rates, codes,
Task numbers, and the PSEB sunset for your tax year before relying on them.**
