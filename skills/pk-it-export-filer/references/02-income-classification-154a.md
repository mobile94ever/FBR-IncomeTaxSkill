# 02 — Income classification (the critical call)

> **This is the highest-stakes decision in the whole filing.** Whether the foreign-client income is **§154A IT-export final tax** or **salary** (or normal-tax business) changes the tax by an *order of magnitude*, changes which IRIS head and tax schedule you use, and changes the audit exposure. Get this right before you touch the form, the calculator, or the wealth statement.
>
> **Standing caveat:** this is preparation guidance, **not formal tax or legal advice**. Where the classification is genuinely ambiguous — an unclear contract, a hybrid arrangement, equity/benefits from the foreign payer, or a large refund riding on the call — **get a qualified advisor's sign-off before submission** (see `10-risks-backyears-and-advisor.md`). It is far cheaper than defending the wrong position in a §177 audit.

---

## 1. The two branches, side by side

You are placing the foreign-client income into **exactly one** of two streams. They are taxed two different ways and never mix in the computation. (Local-employer salary, if any, is a *third* thing — see §6.)

| | **Independent service-exporter** | **Employee of the foreign firm** |
|---|---|---|
| **Tax regime** | §154A **final tax** on gross proceeds | **Salary**, normal slab tax (NTR) |
| **Rate** | **1%** (non-PSEB) / **0.25%** (PSEB) — *verify current rate* | Progressive slabs up to the top rate — *verify current slabs* |
| **IRIS head** | *Business → Other Revenues → Others*; tax in the *Fixed/Final Tax* schedule | *Income from Salary* |
| **Who deducts** | The authorized-dealer **bank**, at realization of proceeds | (Foreign employer usually does **not** withhold PK tax) |
| **This skill?** | **Yes — this is the case this skill is built for.** | No — use the generic **`pk-tax-filer`** skill for normal-slab salary. |

**The contract type is the deciding evidence**, not the job title and not how the money arrives. Read §3 before you decide.

---

## 2. What §154A actually covers

Section 154A is a **domestic "export-from-Pakistan" final-tax regime** for the **export of**:

- **computer software**,
- **IT services**, and
- **IT-enabled services (ITeS)**

…by a person in Pakistan to a foreign client, where the **proceeds are realized into Pakistan through banking channels**. FBR's payment ledger labels these receipts **"Export of Services u/s 154A"** (collection code **64070201** — *informational; verify on the live CPR*).

Typical qualifying work: software development, web/app development, SaaS/product engineering, QA, DevOps, IT support, technical writing, remote system administration, design/animation tied to IT, data processing, call-centre/BPO and similar ITeS — **delivered to a foreign payer under a services/consulting arrangement**.

> **Receipt basis.** §154A income is the **gross proceeds *credited* within the tax year (1 Jul – 30 Jun)** — not invoiced, not accrued. Only money that actually landed in the year counts. (See `01-profile-and-concepts.md`.)

> **CRITICAL — declare the FULL gross, not just the withheld subset.** Your §154A income is the **sum of *all* foreign receipts** from your bank statements, **not** only the inflows on which a bank actually deducted 1%. Banks frequently *miss* the §154A deduction when an inflow is not purpose-coded as IT export (it lands as a plain "home remittance"). The CPR ledger therefore shows only the *withheld* receipts. Declaring only those under-states income. See `05-entering-income-and-final-tax.md` and `03-documents-and-data-sources.md` (PRCs reveal each receipt's purpose code).

### 2a. §65F context (don't go down this road as an individual)
§65F is a historical **100% tax-credit** mechanism linked to IT/IT-export income, conditional on (among other things) ≥80% banking-channel repatriation and return filing. It is relevant *context* — and you will see it cited online — but for a **solo individual exporter the practical, supported path is the §154A final-tax route**, not a §65F credit claim. If someone is steering you toward structuring around §65F, that is an **advisor-level** decision; do not improvise it. *(Confirm the current FBR position for your tax year — §65F's scope and conditions have moved.)*

---

## 3. The contract is the evidence: independent exporter vs employee

This is where misclassification happens. Decide on the **substance of the relationship**, evidenced primarily by the **contract**:

**Points to "independent service-exporter" (§154A):**
- A **services / consulting / contractor agreement** (a "Master Services Agreement", "Independent Contractor Agreement", SOW-based engagement).
- You **issue invoices** for work/milestones.
- You **bear your own costs** (equipment, internet, software, your own time off — unpaid).
- **No employee benefits**: no paid leave, no health/insurance, no pension/EOBI, no bonus-as-of-right, no notice-period/severance entitlement.
- You can (in principle) serve **multiple clients**, set your own hours, use your own tools.
- Payment described as a **fee for services / invoice settlement**, not "salary/wages".

**Points to "employee" (foreign-source **salary**, normal slabs — *not* §154A):**
- An **employment contract / offer letter** with a title, fixed monthly **salary**, defined working hours, leave entitlement, benefits.
- The foreign firm **controls how and when** you work, provides equipment, pays through a payroll/EOR.
- Payslips, benefits, paid leave, an employee handbook.

> **Borderline cases** (e.g. a "contractor" on paper but treated like staff, with fixed hours, benefits, and exclusivity) are exactly where you **escalate to an advisor**. Document your reasoning either way and keep the contract in the audit-defence file.

**Why the distinction is decisive:**
- **§154A**: 1% (or 0.25%) **final** tax on gross — typically a few thousand to tens of thousands of rupees on a large turnover.
- **Salary**: full **progressive slab** tax on the same income — potentially many times higher.
> Tempting as the lower number is, **classify on the substance, not on the tax outcome.** A wrong §154A claim on what is really salary is a high-value exposure.

---

## 4. 1% vs 0.25% — and what PSEB registration takes

| Rate | Who | IRIS Fixed/Final line (verify) |
|---|---|---|
| **1%** | Exporter **not** registered with **PSEB** | "Export of services u/s 154A @ 1%" — code **64060285** *(verify)* |
| **0.25%** | Exporter **registered with PSEB** | "Export of IT/ITeS Services u/s 154A @ 0.25%" — code **64060290** *(verify)* |

- **PSEB = Pakistan Software Export Board.** The **0.25% concessional rate requires active PSEB registration** of the exporter. Without it, the rate is **1%**.
- PSEB registration drops the rate **prospectively** — it applies to **future receipts**, **not retroactively** to receipts already realized at 1%. Registering mid-year does not reclaim the 1% already deducted on earlier inflows.
- **Sunset:** the 0.25% final-tax rate for PSEB-registered IT/ITeS exporters was, per **Budget 2026-27**, extended to **~30 June 2029**. **This date drifts and is set by annual finance legislation — re-verify the current sunset for your tax year against the live FBR/PSEB position before relying on 0.25%.**
- If the person is **not** PSEB-registered, use **1%** for the filing and mention PSEB as a **future** cost-saver (see `10-risks-backyears-and-advisor.md`); don't back-date it.

Use `scripts/pk_export_tax.py` (rate flag for 1% vs 0.25%) to compute the §154A tax on the gross proceeds; see `assets/income-credits-worksheet.md`.

---

## 5. Conditions for FINAL-tax status (and why they're usually nil for a solo individual)

§154A's **final-tax** treatment is **conditional**. Confirm and **document** each limb for the tax year (*re-verify the exact conditions on the current FBR position — they have moved*):

1. **Return of income filed** for the year — you are doing this.
2. **Proceeds repatriated through banking channels** — commonly required at **≥80%** of export income through approved channels. The **PRCs** (Proceeds Realization Certificates) from your bank(s) evidence this and reveal each receipt's purpose code — request one per foreign receipt (`03-documents-and-data-sources.md`; email template in `assets/email-templates.md`).
3. **§165 withholding statement**, *if applicable*.
4. **Sales-tax return**, *if applicable*.

**Why limbs 3 and 4 are usually nil/inapplicable for the typical case** — a **solo individual exporter with no employees and turnover below the provincial services-tax thresholds**:

- **§165** is a *withholding-agent* statement. A solo individual who makes no payments requiring withholding (no salaries to staff, no contractor/rent payments above the withholding thresholds) is **not a withholding agent** for these, so there is **nothing to file** — note this as **N/A**.
- **Provincial sales tax on services** (PRA/SRB/KPRA/BRA, depending on province) applies above a registration/turnover threshold and generally **exempts the export of IT/ITeS** in any case. A below-threshold solo exporter typically has **no provincial ST registration or return** — note as **N/A / below threshold / export-exempt**, and **state which province** you reasoned about.

> **Document the nil/N-A reasoning** in your audit-defence file (one or two lines each). If the person *does* have employees, makes withholdable payments, or is above the provincial ST threshold, limbs 3–4 are **live** — that is an **advisor-level** complication, not a "skip it".

> **Staying in the final regime in IRIS:** leave the **"Option out of PTR"** tab **BLANK**. Opting out (electing normal tax instead of the presumptive/final regime) is the *affirmative* action; doing nothing keeps you in §154A final tax. See `05-entering-income-and-final-tax.md`.

---

## 6. The salary stream (when there's also a local employer)

If the same person **also** drew **local-employer salary** in the year, that is a **separate, third** thing:

- Local salary → **Pakistan-source salary** → **normal slab tax (NTR)**, declared under **Income from Salary**. Nothing to do with §154A.
- It rides on the **same return** but in its **own head and its own tax computation**. The employer's §149 withholding (often **over**-withheld) is claimed as an **adjustable-tax credit** and is what usually turns the whole return into a **refund**.
- See `05-entering-income-and-final-tax.md` (entering salary) and `06-adjustable-tax-credits.md` (the §149 credit — and the **doubled-prefill gotcha**).

So a common, fully-correct picture is: **one return, three components** — (a) salary at slabs, (b) §154A export at 1%/0.25% final, (c) adjustable-tax credits — netting to a **refund**.

---

## 7. Source of income: why §116A (Foreign Income & Assets Statement) is generally NOT triggered

A frequent confusion: *"My client is abroad and pays in foreign currency — so I have foreign-source income and must file the §116A Foreign Income & Assets Statement, right?"* **Usually no.** Here's the reasoning to record:

- Income from **services performed *in* Pakistan** for a foreign client is **Pakistan-source business income under §101** — the *place the work is done* governs the source, not the location or currency of the payer.
- **§154A is itself a domestic "export-*from*-Pakistan"** regime — the law treats this as an *export of services originating in Pakistan*, reinforcing that it is **Pakistan-source**.
- The **§116A Foreign Income & Assets Statement** is triggered by **genuine foreign-source income**, or by **foreign assets above the threshold** (commonly cited around **USD 100,000** — *verify the current threshold for your tax year*). A resident exporter doing the work in Pakistan, with proceeds repatriated home, has **neither** simply by virtue of having a foreign client.

> **So in the standard case, §116A is N/A** — but **document the Pakistan-source memo** (a one-page note: work performed in Pakistan → §101 Pakistan-source → §154A domestic export regime → no foreign-source income → assets below the §116A threshold). Keep it in the audit-defence file (`10-risks-backyears-and-advisor.md`).

> **When §116A *is* live:** if the person genuinely **lives/works abroad part of the year**, holds **foreign bank/brokerage/property/crypto** above the threshold, or has real foreign-source income, then §116A may be required — **escalate to an advisor**; it is outside the standard pattern this file covers.

---

## 8. Quick classification checklist

Run through this and record the answers (this is your classification memo):

- [ ] **What does the contract say** — services/consulting (independent) or employment (salary)? *(decisive)*
- [ ] Do you **invoice**, **bear your own costs**, and get **no employee benefits**? → independent → **§154A**.
- [ ] Is the **work performed in Pakistan**? → **Pakistan-source (§101)** → §154A domestic export; §116A generally **N/A**.
- [ ] Are **≥80% of proceeds repatriated through banking channels**? (PRCs to evidence) — *verify current %*.
- [ ] **PSEB-registered?** → **0.25%**; else **1%**. *(verify current rate + sunset)*
- [ ] **§165** withholding statement and **provincial sales-tax** return — **N/A** for a below-threshold solo individual with no staff? *(document the reasoning; flag if not)*
- [ ] Any **local salary** the same year? → separate **Income from Salary** at normal slabs (see `pk-tax-filer`, and `05`/`06` here).
- [ ] **Foreign assets** above the §116A threshold, or genuine foreign-source income? → **§116A may apply → advisor**.
- [ ] Any **doubt** on independent-vs-employee, hybrid benefits, or a large refund? → **advisor sign-off before submission**.

---

### Next
- Gather the evidence behind these calls → `03-documents-and-data-sources.md` + `assets/filing-checklist.md`.
- Compute the two streams and the §154A tax → `scripts/pk_export_tax.py` + `assets/income-credits-worksheet.md`.
- Enter it in IRIS → `05-entering-income-and-final-tax.md`.

*Codes, rates, thresholds, PSEB sunset, and form labels above are informational and drift between form/finance-act versions — confirm the current FBR position for your tax year on the live form. This file is preparation guidance, not formal tax or legal advice.*
