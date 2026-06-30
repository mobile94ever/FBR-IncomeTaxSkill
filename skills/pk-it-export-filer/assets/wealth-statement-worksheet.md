# Wealth statement worksheet (§116)

Fill this in **before** you touch the IRIS *116 — Wealth Statement* screens. Its only job is to assemble figures that make the **Reconciliation of Net Assets** close to **exactly zero** — IRIS blocks submission if the *Unreconciled Amount* is non-zero. Work through the four blocks in order, then run `scripts/pk_export_tax.py reconcile` (the *reconcile* mode) to prove the gap is 0 before entering anything.

This worksheet is the companion to `references/07-wealth-statement-and-reconciliation.md` (which carries the full IRIS click-paths and field/label/code map) and to the income/credit numbers from `assets/income-credits-worksheet.md` (your **export income** and **total withholding** both feed the reconciliation). All examples below use **generic round numbers** for illustration only — substitute your own.

> **Standing caveat.** This is preparation guidance, not formal tax or legal advice. The opening-wealth reconstruction and the family-support/gift split are the *soft* judgment calls — get a qualified advisor's sign-off on those and on any large-refund return before you submit.

> **Codes drift.** IRIS section/field codes (shown here in parentheses) change between form versions — navigate by the **stable label** and treat any code as a hint to *verify on the live form*.

---

## How the pieces map to IRIS

Three IRIS screens under **116 — Wealth Statement**, all driven by the figures you assemble here:

1. **Personal Assets / Liabilities** — your assets at cost as at 30 June (Block 1 below).
2. **Personal Expenses** — the year's household spend (Block 2 below).
3. **Reconciliation of Net Assets** — opening, income, inflows, expenses, outflows → must net to 0 (Block 3 + the identity in Block 4).

---

## Block 1 — Assets at cost, as at 30 June (opening + closing)

**Rules:** record every asset **at cost** (not market value), as it stood **at the snapshot date**. The *closing* column is this year's 30 June; the *opening* column is the **prior** 30 June (your reconstructed opening wealth on a first return — see the box after the table). Add one row per bank account.

| Asset (IRIS line, label — *code, verify on form*) | Opening (prior 30 Jun) | Closing (this 30 Jun) | Notes |
|---|---:|---:|---|
| Motor Vehicle (Non-Business) (*7008*) | | | At **cost**, per purchase papers |
| Investment (Non-Business) — Bank Account #1 (*7006*) | | | "+" adds the account; Contents = e.g. "Bank Account, Current Account, [your bank]"; IBAN **PKXXBANK…** valid *at the snapshot date* |
| Investment (Non-Business) — Bank Account #2 (*7006*) | | | One row per account; branch not needed (IBAN encodes it) |
| Investment (Non-Business) — Bank Account #3 (*7006*) | | | Add as many "+" rows as you have accounts |
| Cash (Non-Business) (*7012*) | | | Cash in hand **+** mobile-wallet balances (Easypaisa/JazzCash etc.) |
| Other assets at cost (property/shares/etc., if any) | | | Only if genuinely owned |
| **Total assets → Net assets** *(no liabilities → A = net)* | | | Closing total = `--closing`; opening total = `--opening` |

> **Bank account number gotcha.** Use the IBAN/account number that was valid **at the 30 June snapshot** — if an account number later changed, the *opening* and *closing* rows may legitimately carry the **old** number. IRIS reconciles on balances, not on the account label.

> **EXCLUDE from your assets (common over-counting traps):**
> - **[Spouse Name]'s own gold / jewellery** — her separate property, not yours.
> - **Appliances / household effects you already EXPENSED** in Block 2 — don't count them twice (expense *or* asset, not both).
> - **The income-tax REFUND receivable** — recognise it only in the year you actually *receive* it (see `references/09-refund-atl-and-aftermath.md`); a refund does not auto-deposit.
> - **Assets parked in someone else's name** — exclude unless *you* parked *your own* asset under another name (in which case it stays yours and the other person should not also declare it).

> **Opening wealth on a FIRST return.** With no prior wealth statement on file, you *reconstruct* the opening column from evidence: prior 30-June bank balances, asset-purchase papers, and any **gift cheques RECEIVED in a prior year** (those explain opening wealth — keep the bank trail). Distinguish a gift **received** in a past year (raises *opening* wealth) from a gift **given** this year (a *current-year outflow* in Block 3) — different direction, different year. If you owe a back-year return, file it first: it anchors this opening figure (see `references/10-risks-backyears-and-advisor.md`).

---

## Block 2 — Personal expenses (the IRIS line map)

Map your year's household spend to these lines. **Estimates are acceptable** — the **total** is what reconciles; nobody expects to-the-rupee precision. The one hard rule: **do not double-count anything you already claimed as an adjustable-tax credit in `assets/income-credits-worksheet.md`** (the *tax* portion of a phone/internet/vehicle bill is a credit; only the *service charge* is an expense here).

| Expense (IRIS label — *code, verify on form*) | Amount (PKR) | Notes |
|---|---:|---|
| Rent (*7051*) | | Nil if you own / live with family |
| Rates / Taxes / Cess (*7052*) | | **Put the vehicle MOTOR-tax + professional tax + any token-slip penalty HERE** — these are *not* income tax and are *not* credits |
| Vehicle Running / Maintenance (*7055*) | | Fuel, repairs |
| Travelling (*7056*) | | |
| Electricity (*7058*) | | **Nil** if a net-metering bill is net-negative |
| Water (*7059*) | | Nil if own boring |
| Gas (*7060*) | | |
| Telephone (*7061*) | | Mobile + internet **SERVICE** charges only — **EXCLUDE the withholding tax** already claimed as a §236 credit |
| Asset Insurance / Security (*7066*) | | |
| Medical (*7070*) | | |
| Educational (*7071*) | | Children's school/tuition fees |
| Club (*7072*) | | |
| Functions / Gatherings (*7073*) | | |
| Donation / Zakat / Profit-on-Debt / Life-Insurance (*7076*) | | |
| Other Personal / Household (*7087*) | | **The catch-all** — groceries, dining, subscriptions, appliances, misc; IRIS has no "groceries" line |
| (less) Contribution by Family Members (*7088*) | | Money others contributed toward the household, if any |
| **Total Personal Expenses (*7089*, auto-sums)** | | → feeds Block 3 as `--expenses` |

> The vehicle **token-tax slip** has several lines. Only its **"INCOME TAX"** line is an adjustable credit (§234, in the income-credits worksheet). The **motor-vehicle tax**, **professional tax**, and any **penalty** on that same slip belong **here** in Block 2 (line 7052) — they are personal expenses, not credits.

---

## Block 3 — Reconciliation inputs (inflows, tax paid, gifts given)

The reconciliation has three moving parts you must enter (IRIS auto-fills the asset totals but **often does NOT auto-fill the export income or the tax-paid line** — you supply them).

### Inflows (*7049*) — money/sources that funded the year

| Inflow (IRIS label — *code, verify on form*) | Amount (PKR) | Notes |
|---|---:|---|
| Income subject to Normal Tax (*7031*) | | Your **taxable salary** (from the income worksheet) |
| Income subject to Final / Fixed Tax (*7033*) | | Your **GROSS §154A export proceeds received** — *enter this; it is usually NOT auto-filled* |
| Foreign remittance / inheritance / gift **RECEIVED** this year (if any) | | Genuine money in from outside; keep the bank trail |

### Outflows (beyond personal expenses)

| Outflow (IRIS label — *code, verify on form*) | Amount (PKR) | Notes |
|---|---:|---|
| Personal Expenses (*7089*) | | Auto from Block 2 |
| **Income tax PAID/DEDUCTED during the year** — via **Adjustments in Outflows (*7098*)** | | No dedicated line: enter here, labelled "income tax paid/deducted during the year" = your **return's total withholding** (must match the claimed-credits total) |
| Gift(s) **GIVEN** this year (*7091*) | | **Requires a recipient CNIC** (`XXXXX-XXXXXXX-X`) per gift — see the split guidance below |

### The family-support / gift split (the SOFTEST number — get it right)

This is where most filings are weakest and where an audit query lands. Work the residual down with this decomposition rather than plugging one big "gift":

- **Household-running money given to a spouse** (groceries, utilities, home expenses) is a **PERSONAL EXPENSE** → it belongs in **Block 2** (mostly *Other Personal/Household 7087*), **not** as a gift.
- **Money given to someone as their OWN** (a child's/parent's allowance or savings, support to parents) is a genuine **GIFT** → line *7091*, and IRIS **requires that person's CNIC**.
- **ANCHOR the gift figure to ACTUAL bank transfers** in your statements — never back-fill it as a pure residual to force the gap to zero.
- **Split genuine gifts across the NAMED recipients** (each with a CNIC). **Avoid one huge gift to a single non-filer spouse** — that is an audit flag and is usually really *household expense* mislabelled.
- Pakistan has **no general spouse income-clubbing rule** for a genuine **irrevocable** gift, so don't structure it as conditional/returnable. If the residual cannot be substantiated, the real exposure is **§111 unexplained-assets** — fix it with evidence, not with a fake number.

---

## Block 4 — The reconciliation identity (must equal 0)

IRIS computes: **Net Assets Current Year (*703001*, auto) − Net Assets Previous Year (*703002*, you enter the opening) = Increase/Decrease (*703003*, auto)**, then checks it against your flows. The **Unreconciled Amount (*703000*)** must be **0** or submission is blocked.

The identity, in plain terms:

```
Opening net assets
  + Income (normal-tax + §154A final-tax)
  + Other inflows (remittance / gift received / inheritance)
  − Personal expenses
  − Income tax paid (total withholding)
  − Gifts given
  =  Closing net assets        →  gap must be 0
```

> **Consistency rule.** The "income tax paid" in this reconciliation **must equal** the total withholding you claimed as credits in `assets/income-credits-worksheet.md`. If you change a credit (e.g. you drop a phone number that isn't yours, or you correct the **doubled** salary §149 pre-fill — see `references/06-adjustable-tax-credits.md`), come back and update this figure too, or the gap reopens.

### Worked GENERIC example (illustrative numbers only)

A resident individual: salary **PKR 2,000,000** (taxable, normal slab) + IT-export proceeds **PKR 2,400,000** (§154A, gross received), total withholding **PKR ~250,000**, personal expenses **PKR 1,400,000**, a genuine gift to a parent of **PKR 300,000** (recipient CNIC on file), opening net assets **PKR 1,000,000**.

| Component | PKR |
|---|---:|
| Opening net assets | 1,000,000 |
| + Income — normal tax (salary) | 2,000,000 |
| + Income — final/fixed tax (§154A export) | 2,400,000 |
| + Other inflows | 0 |
| − Personal expenses | (1,400,000) |
| − Income tax paid (total withholding) | (250,000) |
| − Gifts given | (300,000) |
| **= Closing net assets (target)** | **3,450,000** |

If your assembled **closing assets in Block 1 also total 3,450,000**, the **gap is 0** and you are clear to enter IRIS. If they don't match, find the **real** missing item (a forgotten account balance, an understated expense, a gift you actually gave) — never force it with phantom cash.

### Run the checker

```
python pk_export_tax.py reconcile \
  --opening   <opening net assets, Block 1 opening total> \
  --income    <salary taxable + gross §154A export proceeds, summed> \
  --inflows   <any remittance/gift-received/inheritance> \
  --expenses  <Block 2 total, 7089> \
  --tax       <total withholding = claimed credits total> \
  --gifts     <each gift given> \
  --closing   <closing net assets, Block 1 closing total>
```

`--income` takes the **single summed total** of both streams (salary + gross
export), and income tax paid is the `--tax` flag. Read flags off the live
`--help` if they differ. **Gap = 0** → reconciled. **Positive gap** (assets grew more than sources explain) → you likely forgot an *inflow* or understated income. **Negative gap** (sources exceed asset growth) → you likely understated *closing assets* or overstated expenses/gifts.

---

## Your blank to fill

```
ASSETS @ 30 JUNE                         OPENING            CLOSING
  Motor Vehicle (cost) ............ ____________      ____________
  Bank account #1 (PKXX…) ......... ____________      ____________
  Bank account #2 (PKXX…) ......... ____________      ____________
  Bank account #3 (PKXX…) ......... ____________      ____________
  Cash + mobile wallets ........... ____________      ____________
  Other (property/shares) ......... ____________      ____________
  -------------------------------------------------------------------
  NET ASSETS (= --opening / --closing) ____________   ____________

PERSONAL EXPENSES (Block 2 total, 7089) ............... ____________

INFLOWS
  Salary taxable (normal tax) ......................... ____________
  §154A export proceeds GROSS (final tax) ............. ____________
  Remittance / gift received / inheritance ............ ____________

OUTFLOWS
  Income tax paid (= total withholding claimed) ....... ____________
  Gift(s) given:
     [Recipient name] — CNIC XXXXX-XXXXXXX-X .......... ____________
     [Recipient name] — CNIC XXXXX-XXXXXXX-X .......... ____________

RECONCILIATION
  Opening + Income + Inflows − Expenses − Tax − Gifts = Closing?
  GAP (must be 0) ..................................... ____________
```

When the gap reads 0 (confirmed by the `reconcile` run), proceed to enter the three Wealth Statement screens, then to **Attributes / Attachments / Submission** (`references/08-attributes-attachments-submission.md`).
