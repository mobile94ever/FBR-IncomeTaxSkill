# 06 — Adjustable-tax credits (and the duplicate-withholding gotcha)

> **Step 7** of the workflow. Output: every legitimate withholding/advance tax that was deducted *from you* during the tax year, entered in the **Tax Chargeable/Payments → Adjustable Tax** schedule so it credits against your computed tax — and **nothing that isn't yours**. Worked alongside `assets/income-credits-worksheet.md` and verified against the **CPR ("Payment Details") ledger** and **Maloomat / Taxpayer Profile** you pulled in `references/03-documents-and-data-sources.md`.
>
> *Preparation guidance, not formal tax/legal advice. For a large refund, a manual override of a system-prefilled credit, or any contested number, get an advisor's sign-off before you submit — see `references/10-risks-backyears-and-advisor.md`.*

This file is the **adjustable-tax (refundable/creditable)** stream. It is a different schedule from the **Fixed/Final Tax** schedule where the §154A export 1% / 0.25% sits — that is covered in `references/05-entering-income-and-final-tax.md`, and final tax is **not** an adjustable credit. The numeric IRIS codes cited below are **informational and drift between form versions** — navigate by the stable field **label** and trust the live screen. The consolidated label/code map is `references/11-iris-field-and-code-reference.md`.

## Table of contents
- [The governing rule](#rule)
- [Where this lives in IRIS](#where)
- [Salary u/s 149 — and the DOUBLED pre-fill gotcha](#s149)
- [s236Y — tax on remitting abroad via card](#s236y)
- [Cellphone s236(1)(a) — verify ownership via PTA](#s236-phone)
- [Internet s236(1)(d) — manual, highest query risk](#s236-internet)
- [Vehicle s234 — only the INCOME-TAX line of the token slip](#s234)
- [Missed-opportunity prompts: s151 & s231AB](#missed)
- [How the credit total feeds the computation](#computation)
- [Credit-by-credit checklist](#checklist)

---

## The governing rule <a name="rule"></a>

**Claim only a credit that is genuinely yours *and* is backed by either (a) an actual deposit visible on the FBR record, or (b) a §164 withholding-tax certificate.** Three corollaries:

1. **Cross-check both FBR data sources.** The **CPR / "Payment Details" ledger** shows what was actually *deposited to the treasury against your CNIC*; **Maloomat / Taxpayer Profile** aggregates third-party-reported withholding. Pull both — one catches what the other misses (e.g., a bank profit or cash-withdrawal deduction you forgot).
2. **Never claim what you can't substantiate or don't own.** If IRIS auto-populates a credit you cannot tie to a deposit or certificate — or that simply isn't yours (a phone number registered to someone else) — **remove it**. An over-claimed credit is the easiest thing for FBR to disallow and the fastest route into a §177 audit, especially on a first-time, large-refund return.
3. **The higher "non-filer / not-on-ATL" rate is a *prompt*, not the claim.** Many withholding sections deduct at a higher rate when you're not on the ATL. Use that only to *remind yourself a deduction happened* — **the credit you claim is whatever was actually deducted and deposited**, filer-rate or non-filer-rate, exactly as the CPR/certificate shows.

> Minor rupee differences between an IRIS auto-populated figure and your certificate are **immaterial** — claim the certified amount and keep the certificate. A *structural* difference (double, half, an extra number) is the signal to stop and investigate.

---

## Where this lives in IRIS <a name="where"></a>

**Data → Tax Chargeable/Payments → Adjustable Tax.** The schedule is a long list of withholding sections; most rows are collapsed until populated. Each row has, typically:

| Column | What goes in it |
|---|---|
| **Receipts / Value / Taxable Amount** | the base on which the withholding was charged (e.g., gross salary, card spend, bill amount, vehicle value) — *(verify the exact label on the live form)* |
| **Tax Collected / Deducted** | the rupees actually withheld — **this is the figure that becomes your credit** |

Some rows are **auto-populated** from third-party data (salary §149, cellphone §236(1)(a)); others you **add manually** with the **"+"** control (internet, s236Y, vehicle, bank profit). Always reconcile every populated row to the CPR/certificate, and add the rows FBR didn't pre-fill.

---

## Salary u/s 149 — and the DOUBLED pre-fill gotcha <a name="s149"></a>

**Row:** *"Salary of Employees u/s 149"* — **code `64020004`** *(verify on the live form)*.
**Claim:** the salary tax your employer actually withheld and deposited, per the **CPR deposits** corroborated by the **employer salary certificate**.

> ### The gotcha: IRIS may pre-fill this at DOUBLE the true figure.
> If your employer filed its **§165 withholding statement twice** (a common employer-side error), IRIS aggregates *both* filings and pre-populates your §149 credit at **roughly twice** what was really deducted. **The CPR ledger — the actual treasury deposits — shows the true amount.** Claiming the doubled pre-fill would inflate your refund on a fabricated credit: a textbook audit trigger and, if encashed, a recoverable demand plus penalty.

**What to do:**

1. **Compute the truth first.** Sum the §149 deposits in the **CPR ledger** for the tax year; confirm it matches the **salary certificate**. That is your claim.
2. **If the IRIS field is editable:** override the doubled pre-fill down to the true CPR amount. IRIS will throw a prompt along the lines of *"tax deductions are auto-populated from withholding statements; changing may require evidence — continue?"* → **press Yes.** **Your salary certificate + the CPR ledger ARE that evidence** — keep both in the offline audit-defence file (`references/10`). You are not inventing a number; you are claiming the *lower, correct, deposited* one.
3. **If the field is locked** (some form versions lock auto-filled rows): you cannot override it yourself. The **employer must revise/withdraw the duplicate §165 statement at source** — a clean self-revision under **§165(2A)** has a ~60-day window *(verify the current window)*, after which it needs §214A condonation or a field-office flag. Use the employer email template in `assets/email-templates.md`. This is **not a filing blocker** in itself — but a locked, doubled credit that you can't reduce means you should pause and get the employer fix (or advisor input) before submitting, because submitting the doubled figure is the wrong move.

Whatever §149 figure you finally claim, it must stay **consistent with the income-tax-paid line in your Wealth-Statement reconciliation** (`references/07-wealth-statement-and-reconciliation.md`) — if you change this credit, change the reconciliation outflow to match.

---

## s236Y — tax on remitting abroad via card <a name="s236y"></a>

**Row:** *"Persons remitting amount abroad through credit/debit/prepaid cards u/s 236Y"* — **code `64151905`** *(verify)*.
**Rate:** an advance tax (around **~10%** historically — **verify the current rate for your tax year**) the bank deducts on **foreign-currency spend on your card** (foreign subscriptions, overseas purchases, international transactions).

- This is **often NOT auto-populated** — you usually **add the row manually**.
- Read the **taxable value** (the card foreign spend) and the **tax deducted** straight off the **CPR ledger** line, and enter both.
- It's small but real money toward your refund — easy to miss because it doesn't always surface in the pre-fill.

---

## Cellphone s236(1)(a) — verify ownership via PTA <a name="s236-phone"></a>

**Row:** *"Telephone & Internet Users u/s 236 — Subscriber of mobile/telephone..."* — **code `64150002`** *(verify)*.
**What:** withholding on **prepaid/postpaid mobile usage**, deducted by the telcos. IRIS usually **auto-populates this from telco data, with one sub-line per phone number**.

> ### Verify *every* number is yours before claiming it.
> Telco data can attach a number to your CNIC that you don't actually use/pay for. **Claiming withholding on a number that isn't yours is an unsubstantiated credit — remove it.**

**How to verify ownership:** check which SIMs are registered on your CNIC via PTA's **SIM Information System (668)** — **SMS your 13-digit CNIC *without dashes* to `668`** from any Pakistani SIM; PTA replies within ~60 seconds with the count of SIMs per network. (Online equivalent: PTA's portal **cnic.sims.pk** — enter CNIC + captcha.) Then:

1. **Match** each auto-filled number to a SIM that is genuinely yours and that you pay for.
2. **Remove** any sub-line for a number that isn't yours (or isn't substantiated by a bill/§164 certificate).
3. **Tie each retained number to its §164 certificate** from the telco. **Minor IRIS-vs-certificate rupee differences are immaterial** — claim the certified figure; don't chase a few rupees.

---

## Internet s236(1)(d) — manual, highest query risk <a name="s236-internet"></a>

**Row:** *"Telephone & Internet Users u/s 236 — internet bill / subscriber of internet"* — **code `64150005`** *(verify)*.
**What:** withholding on your **fixed internet / broadband** bill, deducted by your ISP.

- This is usually **NOT in the CPR ledger** (private ISP, often not surfaced in FBR pre-fill) — you **add it manually** and enter the figures **from your §164 certificate** (request one from `[your ISP]` if you don't have it; most ISPs issue an annual withholding certificate on request).
- **This is the credit most likely to be queried** precisely because it isn't on the FBR record. **Keep the §164 certificate in the audit-defence file** so a query is a one-email answer.
- Do **not** confuse the internet *withholding tax* (an adjustable credit, claimed here) with the internet *service charge* (a personal expense on the Wealth-Statement Telephone line `7061`) — see `references/07`. The service charge entered as a personal expense **excludes** the tax you're claiming here, so you don't double-count.

---

## Vehicle s234 — only the INCOME-TAX line of the token slip <a name="s234"></a>

**Row:** *"Private Vehicle Tax u/s 234"* — **code `64130003`** *(verify)*.
**What:** the **income-tax component** collected with your annual motor-vehicle **token tax**.

> ### Claim ONLY the line labelled "INCOME TAX" on the token-tax slip.
> A token-tax slip bundles several charges. **Only the income-tax line is an adjustable credit.** The others are **NOT income tax** and must **not** be claimed here:
> | Slip line | Treatment |
> |---|---|
> | **Income Tax** (s234) | ✅ claim here as adjustable-tax credit |
> | **Motor Vehicle Tax / token fee** | ❌ personal expense → Wealth Statement *Rates/Taxes/Cess* line `7052` (`references/07`) |
> | **Professional Tax** | ❌ personal expense → `7052` |
> | **Penalty / surcharge** (late token) | ❌ personal expense → `7052`, **never** a credit |

Read the income-tax figure off the slip and enter it; file the slip in the audit-defence pack.

---

## Missed-opportunity prompts: s151 & s231AB <a name="missed"></a>

When you pull **Maloomat / Taxpayer Profile**, scan for two commonly-forgotten deductions and claim them if they're yours:

- **Profit on Debt u/s 151** — **code `64151301`** *(verify)*. Banks withhold (commonly **~15%** — *verify current rate*) on **profit/interest credited to your accounts** (savings profit, term-deposit profit, government securities). Add the row from the bank's §164 profit-and-tax certificate / the CPR.
- **Cash Withdrawal u/s 231AB** — **code `64140101`** *(verify)*. A **0.6%** advance tax on **cash withdrawals by persons not on the ATL** *(verify the current rate/threshold and whether it applies for your status/year)*. If you weren't on the ATL during the tax year, you may have been hit with this — check the CPR and claim it.

Both are pure upside for your refund and are routinely missed because they're not front-of-mind. **Only claim what the CPR/certificate actually shows.**

---

## How the credit total feeds the computation <a name="computation"></a>

IRIS sums every **Tax Collected/Deducted** figure in the Adjustable Tax schedule into your **total adjustable tax paid**. In the **Computations** screen this is **subtracted** from your tax chargeable:

```
Normal-tax (salary slab) liability
  − Adjustable tax already deducted  (this schedule: s149 + s236Y + phone + internet + s234 + s151 + s231AB …)
  = Net normal tax payable / (refundable)
```

The **§154A export final tax** runs on its **own** Fixed/Final Tax line and is **outside** this normal-tax netting (`references/05`). IRIS then nets the whole return together:

- Because a local employer typically **over-withholds salary tax** (large s149 credit) while the slab liability is moderate, this schedule usually produces a **refund** on the normal-tax side.
- That refund commonly **absorbs** any small **§154A shortfall** (the 1% the banks *didn't* deduct on home-remittance-coded inflows — see `references/05` and the income figure note in `SKILL.md`), so the **whole return still nets to a refund** and **no separate payment is needed**. (Confirm the net with `scripts/pk_export_tax.py` before you trust the screen.)

> **Refunds don't auto-deposit.** A net-refund return needs a **Primary bank account + IBAN** in your IRIS profile and a **Section 170 refund application** — see `references/09-refund-atl-and-aftermath.md`. Until then it sits as an unused credit (carry-forward is the fallback).

**Consistency check before you leave this schedule:** the **total withholding** here is the same number you put into the Wealth-Statement reconciliation as **"income tax paid/deducted during the year"** (Adjustments-in-Outflows `7098`). If you edited any credit (e.g., the §149 de-doubling), update the reconciliation so the **Unreconciled Amount stays 0** — `references/07-wealth-statement-and-reconciliation.md`.

---

## Credit-by-credit checklist <a name="checklist"></a>

Use this with `assets/income-credits-worksheet.md`. *(Example figures are GENERIC illustrations, not anyone's real numbers.)*

- [ ] **Pulled BOTH the CPR ledger and Maloomat/Taxpayer Profile** for the tax year.
- [ ] **s149 salary:** claimed the **true CPR-backed** amount; checked it is **not the doubled pre-fill**; overrode (pressed *Yes* on the evidence prompt) or flagged the employer if locked. *(e.g., true ~PKR 150,000 — never the ~PKR 300,000 doubled figure.)*
- [ ] **s236Y card:** added manually from CPR (taxable value + tax). *(e.g., ~PKR 8,000.)*
- [ ] **Cellphone s236(1)(a):** SMS'd CNIC (no dashes) to **668**; **removed numbers not mine**; tied each kept number to its §164 certificate.
- [ ] **Internet s236(1)(d):** added manually from the §164 certificate; certificate filed (highest query risk). *(e.g., ~PKR 5,000.)*
- [ ] **Vehicle s234:** claimed **only the INCOME-TAX line** of the token slip; motor/professional tax + any penalty routed to expenses, not here.
- [ ] **Checked s151 profit-on-debt and s231AB cash-withdrawal** for missed deductions; claimed only if on the CPR/certificate.
- [ ] **Removed every credit I can't substantiate or don't own.**
- [ ] **Credit total reconciles** with the Wealth-Statement income-tax-paid figure (`7098`); reconciliation gap = 0.
- [ ] **All certificates/slips/CPR filed in the offline audit-defence pack** (`references/10`) — nothing to pre-upload on the Attachment tab for this case (`references/08`).

---

**Codes:** consolidated label↔code map in `references/11-iris-field-and-code-reference.md` (and re-verify against the live form). **Final tax (§154A):** `references/05`. **Wealth reconciliation:** `references/07`. **Refund/ATL:** `references/09`. **Audit-defence & advisor:** `references/10`.
