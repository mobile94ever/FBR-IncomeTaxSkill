# 01 — What "Becoming a Filer" Actually Means

> Read this first. Everything else in the skill assumes the user understands these three concepts and how they relate. Most confusion in Pakistani tax filing comes from conflating them.

## Table of contents
- [The three separate things people conflate](#the-three-separate-things)
- [How the ATL is published and updated](#how-the-atl-works)
- [The three taxpayer categories: active filer, late filer, non-filer](#the-three-categories)
- [Financial consequences — concrete numbers](#financial-consequences)
- [The mental model to give the user](#mental-model)

---

## The three separate things people conflate <a name="the-three-separate-things"></a>

There are **three distinct concepts**, and they happen in this order. Having one does NOT give you the next.

| # | Concept | What it is | How you get it |
|---|---------|-----------|----------------|
| 1 | **NTN (National Tax Number) / Registration** | Your tax identity. For an **individual**, the 13-digit CNIC *is* the NTN — there is no separate number issued. You still must register on IRIS to activate it and get login credentials. | Register on IRIS (Form 181). See `02-registration-iris.md`. |
| 2 | **Filing the return** | The annual act of declaring your income, tax, and wealth for one tax year. | Submit Form 114(1) + Wealth Statement 116 in IRIS. See `03-return-filing.md` and `04-wealth-statement.md`. |
| 3 | **ATL (Active Taxpayer List) listing** | The published list of compliant taxpayers. **This is what "being a filer" legally means.** | Automatically follows from filing the relevant year's return (plus a surcharge if you filed late). See `07-atl-deadlines-surcharge.md`. |

**The single most important clarification to give the user:** Having an NTN does **not** make you a filer. Registering only creates your tax identity. You become a filer only when you have **filed the return for the relevant tax year** and your name consequently appears on the ATL. People routinely register, stop there, and wrongly believe they are filers.

> Authoritative basis: FBR states the ATL "is a central record of online Income Tax Return filers for the previous Tax Year." The link is *return filed → name on ATL*, not *NTN obtained → name on ATL*.

---

## How the ATL works <a name="how-the-atl-works"></a>

The ATL is not real-time in the way people expect. Two mechanisms run in parallel:

1. **The annual ATL.** Published **every year on 1 March** and valid until **the last day of February of the next year**. The ATL published on 1 March of a given year is built from the returns filed for the tax year that ended the previous 30 June.
   - Example: The ATL published **1 March 2026** is based on **Tax Year 2025** returns (income year 1 July 2024 – 30 June 2025).
2. **Weekly updates.** The ATL is **updated every Monday** on the FBR website. So if you file late (after the annual list was generated), you can still be added on the next Monday update — provided you also pay the late-filer ATL surcharge (see below and `07-atl-deadlines-surcharge.md`).

**Practical implication for a first-time filer in mid-2026:** To appear on the ATL *now*, you file the **Tax Year 2025** return. Because the normal due date (30 Sep 2025, extended for TY2025 to 31 Oct 2025) has passed, you will be a **late filer** and must pay the **Section 182A ATL-restoration surcharge** to be added on the next weekly update. This is a flat fee by taxpayer category and is **date-keyed**: for an individual it was **Rs. 1,000** when paid **through 30 June 2026**, but the Finance Act 2026 (effective 1 July 2026) raised it to **Rs. 25,000** for an individual — so anyone filing/paying **in or after July 2026 pays the higher figure**. The amount depends on *when* you pay; always verify the current figure on the live IRIS e-Payment screen / current FBR notification before paying (see `07-atl-deadlines-surcharge.md`). Separately, a late filer typically **also** owes the **Section 182(1) late-filing penalty** — this is distinct from the §182A surcharge (see `07-atl-deadlines-surcharge.md`). (Filing the TY2026 return is not possible until that tax year closes on 30 June 2026 and FBR opens the form.)

---

## The three categories: active filer, late filer, non-filer <a name="the-three-categories"></a>

Since the Finance Act 2024 there are **three** statuses, not two:

| Status | Who | How it appears on ATL | Cost |
|--------|-----|----------------------|------|
| **Active filer** | Filed the relevant year's return **on or before the due date** (or an FBR-extended date). | Listed normally. | Free. |
| **Late filer** | Filed the relevant year's return **after** the due date. | Listed **only after paying** the Section 182A ATL surcharge. Also flagged as "late filer," which carries **higher withholding than an active filer** on certain transactions (currently most relevant to immovable-property advance tax under 236C/236K). | §182A ATL-restoration surcharge (flat by category; individual **Rs. 1,000** through 30 Jun 2026, **Rs. 25,000** from 1 Jul 2026 — date-keyed, verify; see `07`) **plus** the separate §182(1) late-filing penalty (see `07`). |
| **Non-filer** | Has **not** filed the relevant year's return. | **Not** on the ATL. | Falls under the **Tenth Schedule (Section 100BA)** — applicable withholding is generally increased by **100%** (i.e., roughly doubled) across many transaction types. |

The "late filer" category is the newest and the one most people don't know about. It exists to penalise habitual late compliance even after they pay to get on the list. The skill should make clear that **filing on time** (active filer) is materially better than *filing late and paying to get listed* (late filer), even though both result in ATL presence.

---

## Financial consequences — concrete numbers <a name="financial-consequences"></a>

Being a filer is primarily about **avoiding punitive withholding**, not about any direct reward. Concrete examples (rates per FBR's Withholding Income Tax Rate Card; reconfirm each year against the current Finance Act):

- **Cash withdrawal (Section 231AB):** A person **not** on the ATL pays **0.8%** advance tax on aggregate daily cash withdrawals exceeding **Rs. 50,000**. Filers pay **nothing** under this section. (The Rs. 50,000 threshold was reintroduced by the Finance Act 2023.)
- **Property purchase (Section 236K) and sale (Section 236C):** Non-filers and late filers pay substantially higher advance tax than active filers. Rates are tiered by property value and revised most years.
- **Vehicle registration / token tax:** Non-filers pay higher advance tax.
- **Dividends and bank profit (sukuk/savings):** Non-filers suffer higher withholding on dividend income and on profit on debt.
- **General rule (Tenth Schedule / Section 100BA):** For most withholding provisions, a non-filer's rate is the standard rate **plus 100%**.

For a salaried remote worker, the day-to-day sting of being a non-filer shows up in **banking** (cash withdrawals, profit on savings) and in any **vehicle or property** transaction. Becoming a filer removes that surcharge.

> Note: These are *withholding/advance* taxes — many are adjustable against final liability when you file. But a non-filer who never files cannot reclaim them, so they become a real cost. This is the practical engine behind "everyone says become a filer."

---

## The mental model to give the user <a name="mental-model"></a>

When explaining to the user, use this framing:

> "Three steps, in order: **(1) Register** to get your tax identity (your CNIC becomes your NTN once activated on IRIS). **(2) File** one tax year's return plus a wealth statement. **(3) Land on the ATL** — which is the thing that actually makes you a 'filer.' Step 1 alone is a common trap: lots of people register, never file, and think they're filers. They're not."

Then point them to the workflow in `SKILL.md`, which sequences these steps with the right reference file at each stage.
