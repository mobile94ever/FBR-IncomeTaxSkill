# 01 — Profile & core concepts

> **Read this first.** Everything else in this skill assumes the person fits the case type below and understands the handful of concepts locked here (filer vs NTN vs ATL, tax-year naming, the resident test, the receipt basis for export income, and the *two-streams / two-regimes / one-return* shape). Misunderstanding any of these is where most of the avoidable mistakes start.
>
> *Standing caveat: this is preparation guidance, not formal tax or legal advice. For the income-classification call, an FBR notice, back-year strategy, the soft gift / opening-wealth figures, or any large refund, recommend a qualified advisor's sign-off before submission (see `10-risks-backyears-and-advisor.md`).*

## Table of contents
- [Who this skill is for (the exact case type)](#who)
- [How this differs from the generic salaried skill](#vs-generic)
- [Concept 1 — Filer vs NTN vs ATL](#filer-ntn-atl)
- [Concept 2 — Tax-year naming, and when a first-timer files](#tax-year)
- [Concept 3 — The resident-individual test](#resident)
- [Concept 4 — The receipt basis for §154A export income](#receipt-basis)
- [Concept 5 — Two streams, two regimes, one return](#two-streams)
- ["Is this you?" decision box](#is-this-you)

---

## Who this skill is for (the exact case type) <a name="who"></a>

This skill targets **one specific, recurring filing**:

> A **Pakistani resident individual** filing an income-tax return that includes **foreign-client IT / IT-enabled (ITeS) / computer-software export income taxed under Section 154A** (a **final tax** — 1% if not PSEB-registered, 0.25% if PSEB-registered), **usually combined with local-employer salary** (taxed on the normal slabs) in the **same tax year**.

In practice this person is very often:

- a **freelancer, independent IT contractor, or remote developer** who invoices a **foreign client** for software / IT / IT-enabled services, receives proceeds into a Pakistani bank account, and also drew **local salary** at some point in the year;
- a **first-time filer** (no prior return or wealth statement on FBR record);
- **filing late and/or on an FBR notice** under **§114(4)** ("Return of Income filed on notice for complete year"), which raises the audit profile and pulls in the ATL late-filer surcharge and back-year questions;
- ending in a **net refund**, because the local employer **over-withheld** salary tax through the year while the §154A export tax is tiny (1% / 0.25%).

If the person is a *genuine employee of a foreign firm* (benefits, no own costs), that is **Pakistan-source salary at normal slabs — not §154A** — and the **generic `pk-tax-filer` skill** is the right tool. The classification call is the single highest-stakes decision in this whole filing; do it before anything else (`02-income-classification-154a.md`).

---

## How this differs from the generic salaried skill <a name="vs-generic"></a>

The companion skill `pk-tax-filer` (its references `01`–`10` and `scripts/pk_tax.py`) covers the **plain salaried filer** end to end — NTN registration, the §114(1) return, normal slabs, the wealth statement, PSID/CPR payments, and ATL. **This skill does not duplicate that generic salaried content.** It is the **§154A-export-specific companion**, and it diverges in four ways:

| | Generic `pk-tax-filer` | This skill (`pk-it-export-filer`) |
|---|---|---|
| **Foreign income** | Defaults a foreign-employer worker to **normal-slab salary** (the safe branch). | The person is an **independent service-exporter** whose foreign receipts are **§154A final tax**. |
| **Income streams** | Typically **one** (salary). | **Two** — §154A export *and* local salary — on one return, taxed two different ways. |
| **Form path for foreign income** | Salary head. | **Business → Other Revenues** (income side) **+** the **Fixed/Final Tax** schedule (tax side). See `05-entering-income-and-final-tax.md`. |
| **Typical outcome** | Often nil/small payable. | Usually a **refund** (over-withheld salary) — needs an audit-aware filing and a separate §170 refund claim. |

When §154A IT/software-export income is in play — **even if the person also has salary** — reach for *this* skill. For pure salaried mechanics it does not repeat, fall back to the generic one.

---

## Concept 1 — Filer vs NTN vs ATL <a name="filer-ntn-atl"></a>

Three separate things, in this order. Having one does **not** give you the next.

| # | Thing | What it is | How you get it |
|---|---|---|---|
| 1 | **NTN / registration** | Your tax identity. For an **individual** the **13-digit CNIC *is* the NTN** — no separate number is issued. You still register on IRIS (Form 181) to activate it and get login credentials. | Register on IRIS. (Generic mechanics: `pk-tax-filer` → `02-registration-iris.md`.) |
| 2 | **Filing the return** | The annual act of declaring income, tax, and wealth for one tax year. | Submit the §114 return **+** the §116 Wealth Statement in IRIS. For this case type, `04`–`08` of this skill. |
| 3 | **ATL (Active Taxpayer List) listing** | The published list of compliant taxpayers. **This is what "being a filer" legally means.** | Follows from filing the relevant year's return — **plus a §182A surcharge if you filed late**. See `09-refund-atl-and-aftermath.md`. |

**The clarification to make every time:** an **NTN alone does NOT make you a filer.** Registering only creates the identity. You are a filer once you have **filed the relevant year's return and your name appears on the ATL.** People routinely register, stop there, and wrongly believe they are filers.

How the ATL publishes (verify the current FBR position for the tax year in question):
- **Annual list** issued **1 March** each year, built from returns for the tax year that ended the prior **30 June**, valid until end-February next.
- **Weekly updates every Monday** — a late filer who files now can be added on the next Monday update **after paying the §182A surcharge** (a **flat** amount by category — Individual **Rs 1,000** / AOP Rs 10,000 / Company Rs 20,000; *not* income-based — **verify on the live form**).
- Confirm status by SMS **`ATL [CNIC-no-dashes]` to 9966** (expect "Active").

> A first-time filer in mid-2026 who wants to appear on the ATL *now* files the **most recently closed** tax year's return; because its due date has passed, they are a **late filer** and pay the flat §182A surcharge to be added on the next weekly update. (See `09`.)

---

## Concept 2 — Tax-year naming, and when a first-timer files <a name="tax-year"></a>

Pakistan's tax year for an individual runs **1 July → 30 June**, and **it is named for the calendar year in which it *ends*.**

- **TY2025 = 1 July 2024 → 30 June 2025.** TY2026 = 1 July 2025 → 30 June 2026. (Illustrative; the rule is stable, the open filing window is not — confirm on IRIS.)
- A tax year's return can only be filed **after that year has closed** (after its 30 June) and FBR has opened the form. So a **first-timer files mid-way through the *following* year** — e.g. a TY2025 return is filed during the second half of 2025 / into 2026.
- The normal **due date** for an individual is commonly end-September, frequently FBR-extended — **do not hard-code it; check the current FBR deadline for the year you are filing.** File ASAP regardless: it caps late exposure and is needed for ATL.

**For §154A export income, the year a receipt belongs to is fixed by the *receipt basis* — see Concept 4.** Match every foreign inflow and every withholding deposit to the **1 Jul – 30 Jun** window of the tax year you are filing.

---

## Concept 3 — The resident-individual test <a name="resident"></a>

This skill assumes a **resident individual**. The standard rule (confirm the current FBR position): an individual is **resident** for a tax year if **present in Pakistan for 183 days or more** in that 1 Jul – 30 Jun year (other limbs, e.g. a government-employee rule, can also apply). Residence is set per year, independently of nationality.

Why it matters here:
- **Residence Status = Resident** is what you select on the **Attributes** tab (see `08-attributes-attachments-submission.md`).
- §154A is a **domestic "export-from-Pakistan"** regime that applies to a **resident** exporting IT/ITeS/software services and realising proceeds through banking channels.
- A resident is taxed on worldwide income in principle — but note the **source nuance** below: foreign-*client* income for work done **in Pakistan** is **Pakistan-source business income** under §101, *not* foreign-source income. That is why a **§116A Foreign Income & Assets Statement is generally NOT triggered** for this case type (that statement needs genuine foreign-source income, or foreign assets above the threshold — commonly ~USD 100,000; **verify**). Keep a one-page **Pakistan-source memo** in the audit-defence file. Full reasoning in `02-income-classification-154a.md`.

If the person was **non-resident** for the year, the whole analysis changes — escalate to an advisor.

---

## Concept 4 — The receipt basis for §154A export income <a name="receipt-basis"></a>

§154A export income is recognised on a **RECEIPT basis**, not an invoice/accrual basis.

- **Only proceeds *credited* to the bank within the tax year (1 Jul – 30 Jun) count.** An invoice raised in June but paid in July falls in the *next* tax year. Work performed last year but paid this year is *this* year's income.
- **The income figure is the GROSS proceeds *received* in the year — the sum of *all* foreign receipts from the bank statements — NOT just the receipts a bank withheld §154A tax on.** This is the single most important number in the filing and the most common error.
  - Banks (authorized dealers) deduct §154A **at realisation**, but frequently **do not** deduct when an inflow is **not purpose-coded as IT export** — it lands as a plain/home remittance with no withholding. The FBR **CPR / "Payment Details" ledger only shows the receipts that *were* withheld.**
  - So the **claimable §154A credit (from the CPR) is often *less* than the full 1%** of gross proceeds → a small **1% shortfall is technically "payable" on the export line**. In this case type that shortfall almost always **nets against the over-withheld salary into an overall refund** — IRIS nets the whole computation, so no separate payment is usually needed (unless you want the export line itself to self-balance). Details and mechanics in `05-entering-income-and-final-tax.md` and `06-adjustable-tax-credits.md`.
- **Never under-declare income down to the CPR-withheld subset.** Declare full gross receipts; request **PRCs (Proceeds Realization Certificates)** from each bank — they prove banking-channel realisation (supports §154A) and reveal each receipt's purpose code (export vs home remittance). See `03-documents-and-data-sources.md`.
- The §154A final-tax status is **conditional** (return filed; proceeds repatriated through banking channels — commonly **≥80%**; §165 withholding statement *if applicable*; sales-tax return *if applicable*). For a solo individual with no employees and below provincial services thresholds, the §165 / sales-tax limbs are usually **nil/inapplicable — document that**. **Verify the current conditions and the ≥80% threshold for your tax year.**
- The **0.25% (vs 1%) PSEB rate** requires **PSEB registration** and applies to **future** receipts (not retroactive). Per Budget 2026-27 the **0.25% final-tax rate was reported extended to ~30 June 2029** — but this sunset has moved before, so **re-verify the current FBR position for your tax year** rather than relying on this note. (Context: §65F is a 100% tax-credit mechanism historically linked to IT export; for individuals the §154A final-tax route is the practical path.) See `02-income-classification-154a.md`.

---

## Concept 5 — Two streams, two regimes, one return <a name="two-streams"></a>

The defining shape of this case: **two income streams, taxed under two regimes, declared on one return — and they NEVER mix in the computation.**

| Stream | Regime | Declared in IRIS under | How it's taxed |
|---|---|---|---|
| **Local salary** | **Normal tax (NTR)** — slab rates | **Income from Salary** head | Sets the slab tax. **Verify the slab table for your tax year.** |
| **Foreign IT/ITeS/software export** | **§154A FINAL tax** | **Business → Other Revenues** (income side) **+** the **Fixed/Final Tax** schedule (tax side) | Flat **1%** (non-PSEB) / **0.25%** (PSEB) on gross proceeds. **Verify the rate/sunset.** |

Key consequences (mechanics in `05`):
- Final-tax income is **excluded from normal taxable income** — so it does **not** push your salary into a higher slab.
- The **same gross export figure appears twice on purpose** — once on the income head (Other Revenues, in the *final-tax* column) and once on the Fixed/Final Tax §154A line. **This is by design and is not double taxation** (the income side keeps it *out* of slab tax; the tax side computes the 1%/0.25%).
- To **stay in the final regime, leave the "Option out of PTR" tab BLANK** — opting out is the affirmative action you do **not** want here.
- Both streams' **withholding credits** (salary §149; foreign-card §236Y; phone §236(1)(a); internet §236(1)(d); vehicle token §234) are claimed on the **Adjustable Tax** schedule — claim **only** what is genuinely yours and on FBR record / §164-certified. The classic gotcha: a **doubled salary §149 pre-fill** if the employer filed its withholding statement twice — claim the **true CPR-backed amount**. See `06-adjustable-tax-credits.md`.

> *FBR rules, slabs, rates, deadlines, IRIS field/section codes, Task numbers, and the PSEB-rate sunset all drift between form versions and tax years. Throughout this skill, navigate by **stable field labels**, treat any **numeric code as informational**, and **confirm the current FBR position for your tax year** before relying on a number.*

---

## "Is this you?" decision box <a name="is-this-you"></a>

Use this skill if you can tick essentially all of these. If any are "no," see the redirect notes.

- [ ] **Resident individual** in the tax year you're filing (≈183+ days in Pakistan — Concept 3). *No → likely a non-resident analysis; escalate to an advisor.*
- [ ] You **exported IT / IT-enabled / computer-software services to a foreign client** and were paid into a Pakistani bank account. *No IT export at all → use the generic `pk-tax-filer` skill.*
- [ ] You provided those services as a **genuine independent service-exporter** — services/consulting contract, your own invoices and costs, **no employee benefits**. *If you're actually a foreign firm's **employee** (benefits, no own costs) → that's Pakistan-source **salary** at normal slabs → generic `pk-tax-filer` skill. Confirm in `02-income-classification-154a.md`.*
- [ ] (Commonly) you **also drew local-employer salary** the same tax year. *Optional — export-only is fine; you'll just skip the salary head.*
- [ ] You can build proceeds from **actual bank receipts** (full-year statements + PRCs), and you understand the income is **gross receipts in the year**, not just the bank-withheld subset (Concept 4).
- [ ] You need to file the **§114 return + the §116 Wealth Statement** (mandatory here), possibly **on a §114(4) notice**, and you'll likely end in a **refund**.

**If this is you →** proceed to `02-income-classification-154a.md` to lock the §154A classification (and the Pakistan-source / no-§116A reasoning), then follow the workflow in `SKILL.md`. **If in doubt on the classification or you have a notice / back-years / large refund, get an advisor's sign-off first.**
