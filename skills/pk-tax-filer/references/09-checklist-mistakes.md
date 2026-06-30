# 09 — Document Checklist, Common Mistakes, and DIY vs. Consultant

> The practical wrap-up: everything to gather before filing, the mistakes that bite first-time filers, and when to bring in a professional. Use the fillable checklist in `assets/filing-checklist.md` to track collection.

## Table of contents
- [Complete document & data checklist](#checklist)
- [Common first-time-filer mistakes](#mistakes)
- [DIY vs. hiring a consultant](#diy-vs-consultant)
- [A sensible filing-day order of operations](#order)

---

## Complete document & data checklist <a name="checklist"></a>

### Identity & access
- **CNIC** (13 digits).
- **Mobile SIM registered in own name** (verify via SMS CNIC → **668**).
- **Personal email** (sole access).
- **IRIS login** (CNIC + password) once registered.

### Income evidence
- **Salary certificate / employer letter** — for a domestic employer. For a **foreign employer**, use **bank statements** showing all salary credits (the proof of income), since no Pakistani salary certificate exists.
- **Full-year bank statements** (1 July – 30 June) for **every** account — to total salary credits and closing balances.
- **IBAN** for each account.
- Any **foreign-currency encashment/credit certificates** (if money arrived in FX) — for remittance evidence and reconciliation.

### Withholding-tax certificates (to claim as adjustable credits)
- **Bank profit / savings** WHT certificate.
- **Mobile / internet / PTCL** advance-tax (carrier certificate or summed bills).
- **Vehicle** token-tax / registration advance-tax receipts.
- **Electricity** WHT (commercial/industrial bills only — usually n/a domestic).
- **FBR Maloomat** printout (third-party data FBR holds) — cross-check nothing is missed.

### Wealth-statement inputs (assets at COST, as at 30 June)
- **Property** documents (purchase cost, date).
- **Vehicle(s)** purchase cost.
- **Bank balances** as at 30 June (closing) — and as at the **prior** 30 June (opening, for first-time filers).
- **Investments** — shares/mutual funds/prize bonds/business capital/foreign assets (cost).
- **Cash in hand** (realistic).
- **Household effects / jewellery** (reasonable value at cost).
- **Liabilities** — outstanding loans/mortgages/credit balances as at 30 June.

### Personal-expense inputs (for the year)
- Rent, utilities, fuel/vehicle running, travel, education, medical, household, functions/donations, gifts given, taxes/loan-interest paid.

### Inflows/outflows to remember (reconciliation)
- **Inflows:** gifts received, loans received, inheritance, **foreign remittances received**, asset-sale proceeds, investment maturities/winnings.
- **Outflows:** gifts given, loans given/repaid.

### Foreign-asset trigger (if applicable)
- Details of any **foreign bank accounts / foreign assets** — needed for the **Section 116A Foreign Income & Assets Statement** if foreign income ≥ US$10,000 or foreign assets ≥ US$100,000.

---

## Common first-time-filer mistakes <a name="mistakes"></a>

1. **Thinking an NTN makes you a filer.** It doesn't — you must **file the return** and appear on the **ATL** (`01-filer-concepts.md`).
2. **Wealth reconciliation not balancing** — the #1 blocker. Usually a **forgotten inflow** (remittance/gift/asset-sale) or **understated expenses** (`04-wealth-statement.md`).
3. **Forgetting bank profit / not entering its WHT** — you lose an adjustable credit and create an income mismatch.
4. **Not declaring personal expenses** (or understating them) — breaks reconciliation because unspent income has to land somewhere.
5. **Mismatch between declared income and bank inflows** — FBR cross-checks via Maloomat; declared salary should align with credits.
6. **Mis-classifying the foreign-employer salary** — treating it as exempt foreign income, or as 1% IT-export income without a genuine services contract/PSEB setup (`05-foreign-salary-classification.md`). The single biggest substantive risk. If the person is genuinely an **independent IT / software / IT-enabled service-exporter** (not an employee), use the dedicated **`pk-it-export-filer`** skill — it is built for the §154A final-tax filing (1% non-PSEB / 0.25% PSEB) and routinely handles salary + export on one return. This skill remains the default for genuine salaried employment; only hand off once the independent service-export branch is genuinely established.
7. **Valuing assets at market instead of cost** — creates phantom gains that won't reconcile.
8. **Plugging the reconciliation with fake cash** — survives submission, invites audit. Find the real missing item.
9. **Assuming "no tax was withheld, so I owe nothing"** — a foreign employer doesn't run Pakistani payroll WHT, so the **full slab tax** typically falls due at filing (`06-tax-rates-slabs.md`). Budget for it.
10. **Filing after the deadline without expecting late-filer status** — you'll need to pay the **Section 182A ATL-restoration surcharge** to get on the ATL, and you carry the late-filer flag. This is a **flat fee by category** that is **date-keyed**: Individual Rs 1,000 / AOP Rs 10,000 / Company Rs 20,000 applied **through 30 June 2026**, raised by the Finance Act 2026 (effective 1 July 2026) to Individual Rs 25,000 / AOP Rs 50,000 / Company Rs 100,000 — the amount depends on **when you pay**, so verify the current figure on the live IRIS e-Payment screen / current FBR notification (see `07-atl-deadlines-surcharge.md`). Note this is **SEPARATE** from the **Section 182(1) late-filing penalty** (0.1% of tax payable per day, capped at 50%, minimum Rs 40,000 — reduced to Rs 5,000 only where 75%+ of income is salary AND salary is below Rs 5,000,000), which a late filer typically also owes (though on a net-refund return it is often nil since it keys off net tax payable) (see `07-atl-deadlines-surcharge.md`).
11. **Using a SIM not in own name** — registration/verification fails (`02-registration-iris.md`).
12. **Filing the wrong tax year** — remember the year is named for the **30 June** it ends on.

---

## DIY vs. hiring a consultant <a name="diy-vs-consultant"></a>

**DIY is realistic when:** a single salary source, straightforward assets, and a clean reconciliation. The IRIS web portal (or Tax Asaan app) plus the bundled calculator/reconciler in this skill cover the mechanics. Most single-salary filers can self-file.

**A consultant earns their fee when:**
- The **foreign-employer salary classification** is genuinely ambiguous (employee vs. service-exporter) — *exactly this user's situation, where one decision can change the tax by an order of magnitude.* A one-time professional opinion here is worth it.
- There are **multiple income streams**, **business/rental income**, or **foreign assets** (116A) in play.
- You've received an **FBR notice** (e.g., 114(4)) or face an **audit/amendment**.
- The **first-year opening wealth** is complex to reconstruct.

**Typical cost in Pakistan:** a simple individual salaried return is inexpensive (commonly a few thousand rupees), rising with complexity. Given the stakes on the classification question, the cost of a single advisory consult is small relative to the downside of getting it wrong.

> Default stance for the skill: **empower DIY** for the mechanics, but **flag the classification consult** clearly so the user makes an informed choice rather than silently adopting a risky position.

---

## A sensible filing-day order of operations <a name="order"></a>

1. **Confirm registration** is granted (`02`).
2. **Gather** everything in the checklist above; pull **Maloomat**.
3. **Resolve classification** (`05`) — default to salaried unless genuinely a service-exporter; consult if unsure.
4. **Compute the tax** with `pk_tax.py calc` (`06`).
5. **Build the wealth statement** and **balance the reconciliation** with `pk_tax.py reconcile` (`04`).
6. **Enter** salary, withholding credits, and the wealth statement in IRIS (`03`).
7. **Generate PSID, pay, get CPR** for any tax payable (`08`).
8. **Submit** (PIN). Confirm both forms in **Completed Tasks** (`03`).
9. If **late**, pay the **Section 182A** surcharge PSID (`07`/`08`).
10. **Verify ATL** via SMS to **9966** (`07`). You're now a filer.
