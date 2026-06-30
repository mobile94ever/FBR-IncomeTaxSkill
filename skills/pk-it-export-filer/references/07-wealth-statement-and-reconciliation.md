# 07 — Wealth Statement (§116) & zero reconciliation

> The Wealth Statement is **mandatory** for a resident individual filing a return, and its **reconciliation is the single most common reason IRIS refuses to submit**. For the §154A export filer this file is doubly important: the export income is *final-tax* income that IRIS often does **not** auto-pull into the reconciliation Inflows, so a perfectly correct income side will still leave a gap unless you enter it yourself. This file maps every line, every exclusion, and the soft family-support/gift number that sinks most filings.
>
> Validate the math with `scripts/pk_export_tax.py reconcile` **before** you touch IRIS, and structure your numbers with `assets/wealth-statement-worksheet.md`. This is preparation guidance, not formal tax/legal advice — for the soft gift / opening-wealth figures and any large refund, get an advisor's sign-off (see `10-risks-backyears-and-advisor.md`).

## Table of contents
- [Where it lives in IRIS](#where)
- [The reconciliation identity (the core rule)](#identity)
- [Personal Assets / Liabilities](#assets)
- [Personal Expenses](#expenses)
- [Reconciliation of Net Assets](#reconciliation)
- [Family support & gifts — the softest number](#gifts)
- [Opening wealth on a first return](#opening)
- [Gift received vs gift given](#received-vs-given)
- [Worked example](#example)
- [Failure table & golden rules](#failures)

---

## Where it lives in IRIS <a name="where"></a>

The Wealth Statement is **embedded inside the individual return**, not a separate task. In the left-nav under **Data** look for **116-Wealth Statement**, with three screens:

1. **Personal Expenses**
2. **Personal Assets / Liabilities**
3. **Reconciliation of Net Assets**

On the on-notice individual form (commonly "Task 2113" — *verify on the live form*, task numbers drift) these screens are present even though the form has no dedicated §154A income line. So you do **not** need a different form to get the wealth statement; you only need to remember to populate it. When you submit, **Completed Tasks** shows the **114 return** (with the 116 inside it) plus the closed notice — there is no separate "116" task to look for. See `08-attributes-attachments-submission.md`.

> Assets are recorded **at COST, as at 30 June** of the tax year (the closing snapshot) — never at market value. Revaluing to market creates a phantom "gain" with nothing to offset it and breaks the reconciliation.

---

## The reconciliation identity (the core rule) <a name="identity"></a>

This is the equation IRIS enforces. The **Unreconciled Amount** (field code `703000`, *verify on the live form*) **must be exactly 0** or IRIS blocks submission.

```
Opening net assets (30 June, prior year)        [Net Assets Previous Year — you ENTER this]
  + Inflows                                       (normal-tax income + FINAL-tax income + remittance/gift/inheritance received)
  − Outflows                                      (personal expenses + income tax paid + gifts given)
  = Closing net assets (30 June, this year)       [Net Assets Current Year — auto from your asset entries]
```

Equivalently, the gap that must be zero:

```
Closing net assets − Opening net assets − (Inflows − Outflows) = 0
```

The §154A-specific trap: the **export income is FINAL-tax income** and goes on the *"Income subject to Final/Fixed Tax"* Inflow line — and IRIS frequently **does not auto-fill it**. If you forget it, your assets will appear to have grown by roughly the export proceeds with "no source," producing a large positive gap. Enter it. See [Reconciliation of Net Assets](#reconciliation).

> Run `python scripts/pk_export_tax.py reconcile ...` first — it computes the gap and tells you which direction you are off, so you debug in a calculator instead of fighting IRIS.

---

## Personal Assets / Liabilities <a name="assets"></a>

Enter everything you owned at **cost as at 30 June**. The lines you will use for this case type (codes informational — *verify on the live form*):

### Bank balances → "Investment (Non-Business) (Account / … / Deposit / …)" (code 7006)

- Use the **"+"** to add **one row per account**. Each row takes the **IBAN / IBFT** number and a free-text **"Contents"** descriptor, e.g. `Bank Account, Current Account, [your bank]`.
- **Branch is not needed** — the IBAN encodes the branch.
- **Use the IBAN/account number valid AT the snapshot date.** If your account number or IBAN later changed, record the **old** one that was live on 30 June — the statement describes that date, not today.
- Enter the **closing balance** of each account on 30 June, from the bank statement.

### Vehicle → "Motor Vehicle (Non-Business)" (code 7008)

- At **cost** (purchase price + on-road costs you capitalized), not current/market value, and not the token-tax valuation.

### Cash & mobile wallets → "Cash (Non-Business)" (code 7012)

- Physical cash in hand **plus** balances in mobile wallets (e.g. Easypaisa/JazzCash/SadaPay-type accounts) at 30 June. Be realistic — a large unexplained cash figure is an audit flag and is the classic "plug" people use to force a balance (don't).

### Liabilities

- Outstanding loans/credit balances at 30 June, if any. Most solo export filers have none.

### What to EXCLUDE (common over-statements)

- **A spouse's own gold / jewellery** — it is **her separate property**, not your asset. Do not list it on your statement.
- **Appliances/household items you EXPENSED** — if you put them in Personal Expenses (Other-Household), do **not** also list them as an asset; that double-counts.
- **The income-tax REFUND receivable** — do **not** recognise the expected refund as a 30-June asset. Recognise it only **when actually received** (it lands in a future year's wealth statement). See `09-refund-atl-and-aftermath.md`.
- **Assets held in someone else's name** — exclude them, **unless** you parked your *own* asset under another person's name (in which case it is still your asset and must be declared, with the trail kept).

---

## Personal Expenses <a name="expenses"></a>

The **Personal Expenses** screen (total code `7089`, *verify on the live form*). Map real spending to these lines. **Estimates are acceptable — the TOTAL is what matters** for the reconciliation, and FBR is not auditing your grocery receipts; it is checking that lifestyle is consistent with income.

| Line (label) | Code* | What goes here / notes |
|---|---|---|
| Rent | 7051 | House rent paid (nil if you own / live rent-free) |
| Rates / Taxes / Cess / Fee | 7052 | **Vehicle motor-tax + professional tax + any token-slip penalty** go here (these are NOT income tax — see `06-adjustable-tax-credits.md`) |
| Vehicle Running / Maintenance | 7055 | Fuel, servicing, repairs |
| Travelling | 7056 | Travel/transport |
| Electricity | 7058 | **Nil** if a net-metering bill is net-negative for the year |
| Water | 7059 | **Nil** if you run your own boring |
| Gas | 7060 | Gas bills |
| Telephone | 7061 | Mobile + internet **SERVICE charges**, **EXCLUDING the withholding tax** already claimed as a credit (don't double-count the tax) |
| Asset Insurance / Security | 7066 | Vehicle/home insurance, security |
| Medical | 7070 | Medical/health |
| Educational | 7071 | Children's fees etc. |
| Club | 7072 | Club membership/fees |
| Functions / Gatherings | 7073 | Events you hosted/attended |
| Donation / Zakat / Profit on Debt / Life Insurance | 7076 | As applicable |
| Other Personal / Household Expenses | 7087 | **The catch-all** — groceries, dining, subscriptions, appliances, misc. IRIS has **no "groceries" line**, so general living goes here |
| Contribution by Family Members | 7088 | Expenses borne by others on your behalf (reduces your figure) |

\* Codes informational — *verify on the live form*.

**Two rules that matter for this case type:**

1. **Exclude tax portions already claimed as adjustable-tax credits.** The phone/internet line (7061) is the *service charge*, not the §236 withholding you claimed as a credit. The vehicle income-tax line of the token slip is a credit (§234), not an expense; the *other* token-slip charges (motor tax, professional tax, penalty) are the expense (7052). See `06-adjustable-tax-credits.md` for the split.
2. **Don't understate to look frugal.** If you earned the income but "spent almost nothing," the unspent money must sit *somewhere* (bank/cash/asset). If it doesn't, the reconciliation breaks. Expenses must be realistic enough that the identity closes against your **actual** asset growth.

---

## Reconciliation of Net Assets <a name="reconciliation"></a>

The third screen. Codes informational — *verify on the live form*.

| Line | Code | How it's set |
|---|---|---|
| Net Assets Current Year | 703001 | **Auto** from your Personal Assets entries |
| Net Assets Previous Year | 703002 | **You ENTER** the opening figure (see [Opening wealth](#opening)) |
| Increase / (Decrease) in Assets | 703003 | **Auto** = current − previous |
| **Inflows** | 7049 | sum of the lines below |
| — Income Subject to Normal Tax | 7031 | Your **salary** taxable income for the year |
| — Income Subject to Final / Fixed Tax | 7033 | **ENTER your §154A export proceeds here** — often **NOT** auto-filled |
| — Foreign remittance / inheritance / gift received | (various) | Any non-income inflows received during the year |
| **Outflows** | 7099 | sum of the lines below |
| — Personal Expenses | 7089 | **Auto** from the Personal Expenses screen |
| — **Adjustments in Outflows** | 7098 | **Put INCOME TAX PAID here** (there is no dedicated line) — label it e.g. *"income tax paid / deducted during the year"*; amount = the **total withholding claimed on the return** |
| — Gifts Given | 7091 | **Requires a recipient CNIC** per gift (see [gifts](#gifts)) |
| **Unreconciled Amount** | 703000 | **MUST be 0** or IRIS blocks submission |

### The two §154A-specific gotchas here

1. **Final-tax export income (7033) is usually NOT auto-filled.** Enter the **same gross export proceeds** you declared under *Business → Other Revenues* and on the *Fixed/Final Tax* §154A line (see `05-entering-income-and-final-tax.md`). Omitting it is the #1 cause of a positive gap roughly equal to your export proceeds.
2. **Income tax paid has no line of its own.** IRIS has no "income tax paid" outflow line, so put it under **Adjustments in Outflows (7098)** with a clear label. **This figure must equal the total withholding you claimed on the return** (salary §149 + §236Y + phone + internet + vehicle §234, etc.). **Keep it consistent:** if you later change a credit (e.g. you removed a phone number you don't own, or fixed the doubled §149 pre-fill — see `06-adjustable-tax-credits.md`), update this reconciliation number to match, or the gap reopens.

---

## Family support & gifts — the softest number <a name="gifts"></a>

This is where most filings are weakest, and it is the line most likely to draw an audit query. Handle it carefully.

**Core distinctions:**

- **Household-running money given to a spouse** (groceries, utility bills, running the home) is **PERSONAL EXPENSE**, not a gift. It belongs in the Personal Expenses screen (mostly Other-Household 7087, plus the specific utility lines), **not** on the Gifts Given line.
- **Money given as the recipient's OWN** (an allowance they keep/save, regular support to parents) **is a gift** — and the **Gift line (7091) requires the recipient's CNIC** (`XXXXX-XXXXXXX-X`).

**How to set the figure (the right method):**

1. **ANCHOR to ACTUAL bank transfers** in your statements — not to a pure residual you back-solve to force the reconciliation to zero. A "residual" gift that has no matching transfer is exactly what an s111 query targets.
2. **Decompose** the total outflow to family:
   - Household consumption → **Personal Expenses**.
   - Genuine gifts → **Gifts Given**, **split across the NAMED recipients** who actually received them (each with a CNIC).
3. **Avoid one huge gift to a single non-filer spouse.** A large lump-sum gift to a non-filing spouse is a recognised audit flag. Spread genuine gifts across the real recipients; reclassify household money as expense.

**Legal backdrop (general, confirm with an advisor):**

- Pakistan has **no general spouse income-clubbing rule** for a **genuine, irrevocable gift** — so a real gift to a spouse is not added back to your income. **Do not structure it as conditional/revocable** (that invites clubbing/disregard). A gift that you can take back is not really a gift.
- **The real exposure** if the residual cannot be substantiated is **§111 unexplained income/assets** — FBR can treat an unexplained net-asset increase as concealed income and tax it at full rates plus penalty. That is why anchoring to real transfers (with the bank trail) matters far more than getting the gap to zero on paper.

> The family-support / gift number is the classic "soft" call. If yours is large or you are unsure how to split it, get an advisor's sign-off before submission (see `10-risks-backyears-and-advisor.md`).

---

## Opening wealth on a first return <a name="opening"></a>

A first-time filer has **no prior-year wealth statement on FBR record**, so there is no system-stored opening figure — **you must reconstruct and ENTER it** (Net Assets Previous Year, 703002) as at 30 June of the prior year, honestly, at **cost**.

- Reconstruct from records: prior 30-June **bank balances** (from statements), **vehicle/property at purchase cost**, a reasonable cash figure, a reasonable household value.
- **Keep the evidence pack** — gift cheques received that built your opening wealth, asset-purchase papers, prior 30-June bank balances. FBR can ask how you arrived at the opening figure. Store it in the offline audit-defence file (see `10-risks-backyears-and-advisor.md`); there is no IRIS slot to pre-attach it.
- A clean, defensible opening statement in year one is the anchor for every future year — get it right once and each later year just builds on it.
- If a **back-year return** is being filed (e.g. an FBR notice for a prior year, or a year you were required to file), that year's closing wealth becomes the next year's opening and removes the reconstruction guesswork — see the back-years decision rule in `10-risks-backyears-and-advisor.md`.

---

## Gift received vs gift given <a name="received-vs-given"></a>

Keep the **direction** and the **year** straight — they are different lines in different directions, and confusing them is a frequent reconciliation error:

- A gift **RECEIVED in a PRIOR year** explains part of your **opening wealth** — it belongs in the reconstructed opening figure, **not** in this year's Inflows.
- A gift **RECEIVED THIS year** is a current-year **Inflow** (banking-channel; keep the cheque/transfer evidence and the giver's details).
- A gift **GIVEN this year** is a current-year **Outflow** on **Gifts Given (7091)** — with the recipient's CNIC.

Same rupees in the wrong year or wrong direction will throw the gap by twice their value.

---

## Worked example <a name="example"></a>

Illustrative, **generic round numbers** — a resident individual with salary + §154A export, first return, Tax Year 20XX:

- **Opening net assets (30 Jun, prior year):** PKR 3,000,000 (bank 1,500,000; car at cost 1,200,000; household 300,000) — reconstructed.
- **Inflows:**
  - Salary (normal-tax income): PKR 2,000,000
  - **§154A export proceeds (final-tax income — entered on 7033):** PKR 2,400,000
  - Gift received this year (from parent, banking channel): PKR 0
- **Outflows:**
  - Personal expenses: PKR 1,800,000
  - Income tax paid (total withholding, via 7098): PKR 300,000
  - Gifts given (to a named recipient, CNIC on file): PKR 200,000
- **Closing net assets should be:** 3,000,000 + (2,000,000 + 2,400,000) − (1,800,000 + 300,000 + 200,000) = **PKR 5,100,000**.

So the closing assets screen must total **PKR 5,100,000** (e.g. bank 3,600,000; car 1,200,000; household 300,000). If your declared closing assets come to PKR 2,700,000 — a **PKR 2,400,000 positive gap** — that is almost certainly the **forgotten §154A export inflow on line 7033**. Add it and it reconciles.

Check it in the calculator (flags are illustrative — run `--help`):

```
python scripts/pk_export_tax.py reconcile \
  --opening 3000000 \
  --income 4400000 \
  --expenses 1800000 --tax 300000 --gifts 200000 \
  --closing 5100000
# -> Reconciled: gap = 0
# (--income is the SINGLE summed total of both streams: 2,000,000 salary +
#  2,400,000 export = 4,400,000; income tax paid is the --tax flag.)
```

---

## Failure table & golden rules <a name="failures"></a>

| Symptom | Likely cause | Fix |
|---|---|---|
| Positive gap ≈ export proceeds | **Forgot the §154A final-tax inflow (7033)** | Enter export proceeds on the Final/Fixed-Tax inflow line |
| Positive gap (general) | Forgot another inflow (remittance/gift received), or understated expenses | Add the inflow; make expenses realistic |
| Negative gap | Understated closing assets, double-counted income, or overstated expenses | Reconcile closing balances to statements; remove double counts |
| Gap appears after editing a credit | Income-tax-paid (7098) no longer matches the return's claimed withholding | Re-sync 7098 to the final total withholding claimed |
| Gap ≈ a single round number | One forgotten gift/transfer of that size | Find the matching bank transfer; record it in the right direction/year |
| IRIS reconciles but FBR queries it | Market-valued an asset (phantom gain), or an unanchored "residual" gift | Restate assets at **cost**; anchor gifts to real transfers |
| Cash-in-hand implausibly large | Used cash as a plug to force the balance | **Don't plug with cash** — find the real missing inflow/outflow/expense |
| Can't set opening figure | First-time filer, no prior statement | Reconstruct opening net assets at cost from records (keep the evidence pack) |

**Golden rules:**

- **The Unreconciled Amount must be exactly 0** — but never force it with a fake cash figure or an unsubstantiated "family support" residual. A forced balance submits, then invites audit.
- **Enter the §154A export proceeds as a Final/Fixed-Tax inflow (7033)** — IRIS won't do it for you.
- **Income tax paid goes under Adjustments in Outflows (7098)** and must equal the return's claimed withholding — keep them in lockstep.
- **Anchor the family-support/gift number to real bank transfers**, decompose household money to expense, name every gift recipient, and avoid one huge gift to a non-filer. The real risk is **§111**, not the gap.
- **Assets at cost, as at 30 June.** Exclude spouse's gold, expensed appliances, the refund receivable, and others' assets.

Use `assets/wealth-statement-worksheet.md` to structure the numbers and `scripts/pk_export_tax.py reconcile` to prove the gap is zero before you open IRIS. For the high-stakes soft calls (large gift figure, reconstructed opening wealth, big refund), get an advisor's sign-off — this skill is a preparation aid, not formal tax or legal advice.
