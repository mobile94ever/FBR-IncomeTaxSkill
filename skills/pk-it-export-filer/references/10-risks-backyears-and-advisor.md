# 10 — Risks, Back-Years & the Advisor

> The last-mile risk file. By the time you reach this stage the return is computed, entered, reconciled, and (probably) submitted. This file is about **defending it**, **deciding which prior years to touch**, and **knowing exactly when to put a qualified human between you and the FBR**. It is deliberately conservative: a §154A export + salary refund return is a textbook audit-profile, and the cheapest insurance is being ready before any query lands.
>
> **Standing caveat:** this is preparation guidance, not formal tax or legal advice. For the classification call, any FBR notice or back-year, the soft gift / opening-wealth figures, and any large refund, **a qualified advisor's sign-off is non-negotiable** — see [When to engage an advisor](#advisor). Verify every rate, section, threshold, and deadline against the current FBR position for *your* tax year before relying on it.

## Table of contents
- [The audit-selection cluster (why this return draws attention)](#cluster)
- [The single audit-defence file (assemble it once)](#defence-file)
- [Back-years: the decision rule](#backyears)
- [PRCs — what they prove and the purpose-code diagnostic](#prc)
- [Employer duplicate-withholding: fix it at source](#duplicate)
- [PSEB: future optimization (1% → 0.25%)](#pseb)
- [§116A foreign income/assets — usually not triggered, but document it](#s116a)
- [When to engage an advisor, and what to hand them](#advisor)
- [Closing caveat](#caveat)

---

## The audit-selection cluster (why this return draws attention) <a name="cluster"></a>

No single feature of this filing is wrong. The problem is that **several audit-flag features stack on one return**:

| Flag | Present in this case type because… |
|---|---|
| **First-time filer** | Often a freelancer/contractor filing for the first time — no prior return history to corroborate against. |
| **Large net refund** | The local employer over-withheld salary tax while the §154A export tax is tiny (1%), so the return nets to a refund (see `references/09-refund-atl-and-aftermath.md`). Refunds are scrutinised before they are paid. |
| **Manual override of a system-prefilled withholding** | You override the doubled §149 salary credit down to the true CPR figure (see `references/06-adjustable-tax-credits.md`). Any taxpayer-initiated downward edit of an FBR-prefilled number is a known trigger. |
| **Late filing / on-notice (114(4))** | Filing on a notice (commonly "Task 2113" — *verify on the live form*) or after the deadline raises the profile further. |
| **Export final tax** | A final-tax regime claimed on foreign receipts invites a "is this really §154A, and was *all* of it declared?" question. |

**These positions can be entirely correct.** Selection for audit (§177) or a question (§122/§176) is not an accusation — it is a request for evidence. The mitigation is not to avoid the positions; it is to **make any query answerable in a single, complete response**. That is the audit-defence file below.

> **Advisor note:** because this exact cluster is what tends to get selected, get advisor sign-off **before** submission, not after a notice arrives. The cost of review is trivial against the cost of a contested assessment.

---

## The single audit-defence file (assemble it once) <a name="defence-file"></a>

Build **one** folder (physical or digital) the day you file, so that any §177/§122/§176 query is answered by attaching this set — not by scrambling months later. Note that **IRIS has no slot to pre-attach most of this** on a §154A final-tax return (the Attachment tab only accepts specific categories — see `references/08-attributes-attachments-submission.md`); it lives **offline** and is produced **only on query**.

Contents:

1. **Salary side**
   - Salary certificate from [your employer] (full-year gross, tax withheld).
   - **CPR / "Payment Details" ledger** showing the *actual* §149 deposits — this is the evidence that the true credit is the lower figure, not the doubled pre-fill.

2. **Export side (the heart of the §154A case)**
   - The **foreign services / consulting contract** with [your client] — the single most important document for the "independent service-exporter, not employee" classification (see `references/02-income-classification-154a.md`).
   - **All foreign-receipt records** from bank statements: every inflow for the tax year (1 Jul – 30 Jun), reconciled to the **gross** proceeds you declared. Remember the income figure is **all receipts**, not just the bank-withheld subset.
   - **PRCs (Proceeds Realization Certificates)** — one per foreign receipt where possible (see [below](#prc)).
   - Invoices issued to the foreign client.

3. **Every adjustable-tax credit's backing**
   - Each **§164 withholding certificate** (phone, internet, etc.), the **§236Y** card-spend CPR line, the **vehicle token-tax slip** (highlighting the *income-tax* line only), and the matching **CPR ledger** entries. The **internet (§236(1)(d))** certificate is the one most likely queried — keep it on top.

4. **Opening-wealth pack** (first-time filer)
   - Evidence reconstructing your **30-June opening wealth**: prior 30-June bank balances, asset-purchase papers, and **gift cheques/transfers received in prior years**. Distinguish a gift *received in a prior year* (explains opening wealth) from a gift *given this year* (a current-year outflow) — see `references/07-wealth-statement-and-reconciliation.md`.

5. **Gift / transfer bank trail** (this year)
   - Bank evidence for every current-year gift given, mapped to the **named recipient** and their **CNIC** (the IRIS Gift line requires a recipient CNIC). Household-running money to a spouse is **personal expense**, not a gift.

6. **A one-page Pakistan-source memo**
   - A short written note: foreign-*client* income for work performed **in Pakistan** is **Pakistan-source business income (§101)**; §154A is a domestic "export-from-Pakistan" final-tax regime; therefore **no §116A** is triggered (see [§116A](#s116a)). This pre-empts the "why no Foreign Income & Assets Statement?" question.

> **Tip:** keep a copy of the **filed return + Wealth Statement PDF** and the **closed-notice confirmation** from Completed Tasks at the front of the file. See `assets/filing-checklist.md` for the collection checklist and `assets/advisor-handoff-template.md` to package the same set for an advisor.

---

## Back-years: the decision rule <a name="backyears"></a>

**Step 0 — enumerate the full IRIS inbox first.** Before deciding anything, open IRIS and list **every** outstanding item: each notice's **tax year + section + due date**. Do not act on the current year in isolation — a back-year notice you ignore can become a much larger problem than the current return.

Then apply this rule, year by year:

| Situation | What to do | Why |
|---|---|---|
| **(a) Any year WITH an FBR notice** | **Must be addressed** (file or formally respond by the due date). | Ignoring a notice can lead to an **ex-parte best-judgment assessment u/s 121**, plus **§182 penalty** and **§205 default surcharge** — the FBR estimates your income against you. |
| **(b) Any year you were REQUIRED to file** — i.e. **taxable income**, **OR** owned a **motor vehicle of engine capacity ≥ 1000cc**, **OR** owned **immovable property above the filing threshold** *(verify the current thresholds for that year)* | **File voluntarily**, before a notice issues. | Filing voluntarily avoids penalties that attach once a notice issues, and each filed prior year **anchors your opening wealth** for the current return's reconciliation. |
| **(c) Years with no income, no qualifying asset, and no notice** | **May be left.** | The FBR's reach-back is **time-limited**; there is no obligation and no opening-wealth benefit. |

Notes:
- The **car ≥1000cc** and **property** triggers are *filing-requirement* triggers independent of whether tax is due — owning the asset alone can require a return for that year. **Verify the engine-capacity and property thresholds in force for the specific year.**
- A back-year filed under (b) **also strengthens the current year**: it puts a real, FBR-recorded opening wealth on file instead of a reconstructed one.

> **Advisor note:** the moment a back-year **notice** exists, or a year is borderline-required, route it through an advisor. §121/§182/§205 exposure and condonation requests are not DIY territory.

---

## PRCs — what they prove and the purpose-code diagnostic <a name="prc"></a>

A **Proceeds Realization Certificate (PRC)** is issued by the authorized-dealer bank for a foreign receipt. Request **one per foreign receipt** from [your bank].

What a PRC does for you:

1. **Proves realisation through banking channels** — the conditionality limb of §154A final-tax status (proceeds repatriated through the banking system, commonly ≥80%). This is the document that supports the **export-of-services** characterisation.
2. **Reveals the purpose code of each receipt** — and this is the **diagnostic** that explains the *un-withheld* receipts.

**The purpose-code diagnostic.** Banks deduct §154A **only** when an inflow is purpose-coded as an **IT/ITeS export of services**. When the same client's money arrives coded as a **plain / home remittance**, the bank does **not** deduct — so that receipt **never appears in your CPR ledger**, even though it is fully part of your export income. The PRC's purpose code is what lets you separate:

- receipts **withheld** (in the CPR — supports your claimable §154A credit), from
- receipts **not withheld** (coded as remittance — still **gross income**, but no credit).

This is exactly why the **income figure is all receipts** while the **claimable credit is only the CPR subset** — producing the 1% **shortfall** that normally nets against over-withheld salary into a refund (see `references/05-entering-income-and-final-tax.md` and `references/06-adjustable-tax-credits.md`). The PRC set is your evidence that you declared *more* income than the bank withheld on — a conservative, defensible position. Use `assets/email-templates.md` for the bank PRC-request email.

---

## Employer duplicate-withholding: fix it at source <a name="duplicate"></a>

If IRIS pre-filled your **§149 salary credit at double** the true figure, the cause is almost always the **employer filing its §165 withholding statement twice**. You **claim the true, CPR-backed amount** on your return regardless (see `references/06-adjustable-tax-credits.md`) — so this is **not a filing blocker**.

The clean fix at source:

- Ask [your employer] to **revise / withdraw the duplicate §165 statement**. A self-revision under **§165(2A)** has a **60-day window** (from the original filing) in which the employer can correct it without involving the field office. *(Verify the current window — these procedural timings drift.)*
- **After** that window, correcting the statement needs **§214A condonation** or a field-office flag — slower, and the employer's problem, not yours.
- **Priority: low.** Because you already claim only the lower, evidence-backed figure, the duplicate at FBR's end is a discrepancy to clean up, not something that affects your refund. Pursue it, but do not let it hold up filing.

Use the employer-confirmation template in `assets/email-templates.md`.

---

## PSEB: future optimization (1% → 0.25%) <a name="pseb"></a>

Registration with the **Pakistan Software Export Board (PSEB)** drops the §154A export rate from **1% to 0.25%** — a 4× reduction in the final tax on export proceeds.

Key points:

- The reduced rate applies to **future receipts** — registering **now does not retroactively** re-rate proceeds already realised this year.
- Maintain **banking-channel repatriation** (commonly ≥80% of proceeds through the banking system) to keep both the §154A final-tax status *and* eligibility for the reduced rate.
- **Sunset:** the 0.25% concessional final-tax rate was, per Budget 2026-27, **extended to ~30 June 2029** (previously slated to expire 30 June 2026). **Re-verify the current sunset date and the exact eligibility wording for your tax year** — this is a recurring budget-line item and it moves. ([Budget 2026-27 extension report](https://www.brecorder.com/news/40187354/it-it-enabled-services-reduced-rate-of-final-tax-provided-to-exporters-registered-with-pseb); [freelancer/PSEB overview](https://cssprep.com.pk/freelancer-income-tax-pakistan/))
- Context, not action item: **§65F** historically provided a 100%-tax-credit mechanism linked to IT export. For an individual, the practical path is the **§154A final-tax route**, not §65F — see `references/02-income-classification-154a.md`.

So the optimization is forward-looking: **register with PSEB before next year's receipts** to halve-and-then-some the export rate, and confirm the rate/sunset still stands when you file.

---

## §116A foreign income/assets — usually not triggered, but document it <a name="s116a"></a>

A **§116A Foreign Income & Assets Statement** is a *separate* statement from the §116 Wealth Statement, required when a resident has **genuine foreign-source income** or **foreign assets above the threshold** (commonly cited around **USD 100,000** — *verify the current threshold*).

For this case type it is **generally NOT triggered**, and you should **document why**:

- Foreign-*client* income for work performed **in Pakistan** is **Pakistan-source business income under §101** — not foreign-source income.
- **§154A is a domestic "export-from-Pakistan" final-tax regime**, not a foreign-income regime. The money is earned in Pakistan and exported; the client merely happens to be abroad.
- Therefore, absent **actual foreign assets above the threshold** (a foreign bank account, foreign property, foreign securities, etc.), **no §116A is due**.

Put the one-page **Pakistan-source memo** (item 6 in the [defence file](#defence-file)) on record so the "why didn't you file §116A?" question is answered before it is asked. **If the person genuinely holds foreign assets above the threshold, §116A *is* required — route that to an advisor.**

---

## When to engage an advisor, and what to hand them <a name="advisor"></a>

This skill is a preparation aid; it **complements, it does not replace, professional advice**. Engage a qualified tax advisor — and treat their **sign-off as non-negotiable** — for any of:

- **The classification call.** §154A export vs salary vs normal business is the highest-stakes decision in the whole filing and can change the tax by an order of magnitude (see `references/02-income-classification-154a.md`). Borderline employee-vs-contractor facts especially.
- **Any FBR notice or back-year.** §114(4) notices, §121/§122 exposure, condonation, ex-parte assessments — see [Back-years](#backyears).
- **The soft figures.** Family-support / gifts given, and a reconstructed **opening wealth** on a first return. These are the audit-soft numbers; the real exposure if a residual can't be substantiated is **§111 unexplained-assets** (see `references/07-wealth-statement-and-reconciliation.md`).
- **Any large refund.** Refund returns are scrutinised before payment; an advisor's review of the computation and the §170 application is cheap insurance.
- **§116A** if there are genuine foreign assets at/above the threshold.

**What to hand them:** use `assets/advisor-handoff-template.md` — a one-page brief packaging the **whole return + Wealth Statement, the audit-defence file index, the open classification question, and the back-year issue**. Giving the advisor the complete picture (not just the question) is what makes the review fast and the sign-off meaningful. You can generate the supporting numbers with `scripts/pk_export_tax.py` (salary slab tax + §154A export tax + net refund/payable + the reconciliation gap).

---

## Closing caveat <a name="caveat"></a>

**This file — and this entire skill — is preparation guidance, not formal tax or legal advice.** Rates, sections, thresholds, IRIS field codes, Task numbers, slab tables, deadlines, and the PSEB-rate sunset all drift between form versions and budget cycles; **confirm the current FBR position for your tax year before relying on anything here**. For the classification call, any notice or back-year, the soft gift/opening-wealth figures, or any large refund, **engage a qualified advisor and get sign-off before you submit**. The positions in this case type can be entirely correct — the job of this file is to make them *defensible* and to know when a professional must own the call.

---

### Sources (verify current at filing time)
- [IT/ITeS reduced 0.25% final tax — Budget 2026-27 extension (Business Recorder)](https://www.brecorder.com/news/40187354/it-it-enabled-services-reduced-rate-of-final-tax-provided-to-exporters-registered-with-pseb)
- [Freelancer income tax & §154A / §65F overview](https://cssprep.com.pk/freelancer-income-tax-pakistan/)
- [One percent tax on export proceeds where tax credit not available (Board of Investment)](https://invest.gov.pk/node/1550)
