# 05 — Foreign-Employer / Remote-Work Salary: The Critical Classification

> **This is the highest-stakes decision in the entire filing.** Getting it wrong in either direction is costly: over-pay by mis-treating a legitimately concessionary stream as ordinary salary, or under-pay (and invite penalty/reclassification) by mis-treating ordinary employment as concessionary IT-export income. This file gives the law, the reasoning, the decision tree, and the exact caveats the skill must surface.

## Table of contents
- [The bottom line](#bottom-line)
- [Step A — Is the salary Pakistan-source? (Section 101)](#section-101)
- [Step B — Does the foreign-salary exemption apply? (Section 102)](#section-102)
- [Step C — The IT-export final-tax regime (Section 154A) and why it usually doesn't apply to an employee](#section-154a)
- [The decision tree](#decision-tree)
- [Employee vs. independent service-exporter: how to tell them apart](#employee-vs-exporter)
- [The Pakistan–Germany tax treaty](#dtt)
- [Foreign remittances and the Section 111(4) shield](#remittance-shield)
- [PKR conversion and which figure to declare](#pkr)
- [Foreign Income & Assets Statement (Section 116A)](#116a)
- [What the skill must tell the user (the caveat block)](#caveat)

---

## The bottom line <a name="bottom-line"></a>

For a **resident individual** who **physically performs the work in Pakistan** under an **employment contract** with a foreign (German) employer, and is **paid in PKR into a Pakistani account**:

> The salary is **Pakistan-source income** (Section 101), **fully taxable at normal salaried slab rates**, declared under **"Income from Salary."** The Section 102 foreign-salary **exemption does not apply** (work isn't exercised abroad and no foreign tax was withheld). The 0.25%/1% **IT-export final-tax regime is for independent service-exporters/freelancers, not employees**, so it does not *legally* apply to a genuine employee — even though, in market practice, some remote workers use it.

That's the defensible position. The rest of this file is the reasoning and the edge cases.

---

## Step A — Is the salary Pakistan-source? (Section 101) <a name="section-101"></a>

Section 101 of the Income Tax Ordinance 2001 fixes the **geographical source** of income. For salary:

- **101(1)(a):** "Salary shall be Pakistan-source income to the extent to which the salary … is received from any **employment exercised in Pakistan, wherever paid**."
- **101(16):** "An amount shall be foreign-source income to the extent to which it is **not** Pakistan-source income."

The trigger is **where the employment is exercised**, not where the employer sits or where payment originates. A person sitting in Islamabad doing the work is **exercising the employment in Pakistan**, so the salary is **Pakistan-source** — *wherever paid*, including paid by a German company in PKR or in foreign currency.

PwC Pakistan states the same: an employee's gross salary is Pakistan-source and taxable in Pakistan if it is earned from **employment exercised in Pakistan**, wherever paid.

The most directly on-point authority is **PASHA** (Pakistan Software Houses Association), whose policy work on remote workers states that income from an employment contract is "salary" under Section 12, and Section 101 makes it Pakistan-source if the employment is exercised in Pakistan — concluding such remote employees "are obliged to pay taxes on their salary income like other salaried employees."

**Conclusion of Step A:** Pakistan-source. Proceed to Step B only to confirm no exemption rescues it from normal taxation.

---

## Step B — Does the foreign-salary exemption apply? (Section 102) <a name="section-102"></a>

Section 102 can exempt **foreign-source** salary of a resident — but only under specific conditions:

- **102(1):** "Any **foreign-source** salary received by a resident individual shall be **exempt** from tax **if** the individual has **paid foreign income tax** in respect of the salary."
- **102(2):** A resident is treated as having paid foreign income tax if **tax was withheld** from the salary by the employer **and paid to the revenue authority of the foreign country in which the employment was exercised**.

This **fails twice** for our user:

1. **It must be foreign-source.** Per Step A, this salary is **Pakistan-source** (work exercised in Pakistan), so Section 102 never even engages.
2. **Foreign tax must have been paid/withheld.** No German tax is withheld (the employer pays gross into a PKR account). Even if (hypothetically) the income were foreign-source, with **no foreign tax paid**, the exemption still wouldn't apply.

The Karachi Tax Bar's reading is the same: Section 102 requires foreign income tax to have actually been paid/withheld for the exemption to operate.

**Conclusion of Step B:** No exemption. The Pakistan-source salary is taxed at **normal salaried slabs** (`06-tax-rates-slabs.md`).

---

## Step C — The IT-export final-tax regime (Section 154A) and why it usually doesn't apply to an employee <a name="section-154a"></a>

This is the regime people *want* to use because it's dramatically cheaper. It's real, but it's **for exporters of services, not for employees**.

**What it is:** Section 154A / the Twelfth Schedule taxes **export of IT and IT-enabled services** as a **final tax** on the export proceeds, collected by the bank on realisation. Per FBR's Withholding Income Tax Rate Card (Section 154A):
- **0.25%** of proceeds for exporters **registered with PSEB** (Pakistan Software Export Board) — *0.5% for non-filers*.
- **1.00%** of proceeds in **"any other case"** (not PSEB-registered) — *2.00% for non-filers*.
- Conditioned on repatriating the proceeds through banking channels (commonly cited as **≥80%** repatriation), and on the income being from **export of services**.

**Why it doesn't fit a genuine employee:** the regime applies to a **service exporter** operating under a **services/consultancy agreement** — i.e., someone selling services to a foreign client and invoicing for them. An **employee** is under an **employment contract** and earns **salary**, which Section 101 routes to the **salary** head, not to export proceeds. PASHA explicitly distinguishes the two and flags the **reclassification of employees as freelancers** as a tax-avoidance concern, not a legitimate planning route. A practitioner Q&A on a person working remotely for a foreign institution put it bluntly: you can use the 1% final-tax code **only if "your contract should be of providing services instead of salary."**

**So the classification turns on the actual relationship:**
- Genuine **employment** (payslip, benefits, treated as staff, told what to do and how) → **salary**, normal slabs. The IT-export rate is **not** legally available.
- Genuine **independent service provision** (you invoice, bear your own costs, no employee benefits, control your own means) → potentially **154A IT-export final tax**, *if* you also register with PSEB (for 0.25%), code your bank receipts correctly, and repatriate properly.

Using the IT-export rate while actually being an employee is exactly the **misclassification** the authorities are watching for; it carries penalty and reassessment risk. The skill should present the cheaper route honestly as **conditional on the relationship genuinely being service-export**, never as a default trick for employees.

> **Handoff (conditional):** If the person is genuinely an **INDEPENDENT IT / software / IT-enabled service-EXPORTER (not an employee)**, use the dedicated **`pk-it-export-filer`** skill — it is built for the §154A final-tax filing (1% non-PSEB / 0.25% PSEB) and routinely handles salary + export on one return (Business → Other Revenues + the Fixed/Final Tax schedule, combined return incl. 114(4) on-notice, refund, PSEB). This skill remains the **default for genuine salaried employment** — only hand off once the independent service-export branch is genuinely established.

---

## The decision tree <a name="decision-tree"></a>

```
Is the user a RESIDENT individual? (in Pakistan ≥183 days in the tax year, broadly)
  └─ Yes → continue. (If non-resident, different rules; out of scope.)

Where is the work physically performed?
  ├─ In Pakistan → salary is PAKISTAN-SOURCE (Section 101). Continue.
  └─ Abroad (user physically outside PK while working) → may be FOREIGN-SOURCE; Section 102 exemption may apply IF foreign tax was paid. (Edge case; advise professional.)

[Pakistan-source path] Was any FOREIGN tax withheld/paid on the salary?
  ├─ No → Section 102 cannot apply anyway. Salary taxed at NORMAL SLABS. ← THIS USER
  └─ Yes → still Pakistan-source if work in PK; foreign tax may be creditable (Section 103/DTT), not exempt.

Is the relationship genuinely EMPLOYMENT or genuinely SERVICE-EXPORT?
  ├─ Employment (payslip, benefits, staff) → file as SALARY, normal slabs. IT-export rate NOT available. ← DEFAULT FOR THIS USER
  └─ Independent service-export (invoices, own costs, services contract) →
        ├─ PSEB-registered → 154A final tax @ 0.25% (filer)
        └─ Not PSEB-registered → 154A final tax @ 1% (filer)
        (Requires correct bank purpose coding + repatriation. Get professional confirmation.)
```

For **this user** (3 years as a remote *employee* of a German company, "treated like a normal job," paid in PKR), the tree lands squarely on: **Pakistan-source salary, normal slabs, "Income from Salary."**

> **If the relationship is genuinely INDEPENDENT service-export (not an employee):** use the dedicated **`pk-it-export-filer`** skill — it is built for the §154A final-tax filing (1% non-PSEB / 0.25% PSEB) and routinely handles salary + export on one return (Business → Other Revenues + the Fixed/Final Tax schedule, combined return incl. 114(4) on-notice, refund, PSEB). Keep the default here as salaried — only hand off once the independent service-export branch is genuinely established.

---

## Employee vs. independent service-exporter: how to tell them apart <a name="employee-vs-exporter"></a>

When the user is unsure which they are, these indicators help (no single one is decisive; weigh the whole picture):

| Indicator | Points to EMPLOYEE (salary) | Points to SERVICE-EXPORTER (154A) |
|-----------|----------------------------|----------------------------------|
| Contract title | "Employment agreement" | "Services / consultancy agreement," SOW |
| Payment basis | Fixed monthly salary, payslips | Invoices you raise per period/deliverable |
| Benefits | Paid leave, health, bonuses as staff | None; you cover your own costs |
| Control | Employer sets hours, methods, supervision | You control how/when you deliver |
| Tools/expenses | Provided/reimbursed by employer | You provide and bear them |
| Exclusivity | Typically work for them only | Free to serve multiple clients |
| Bank receipt purpose code | Usually treated as salary/remittance | Should be coded as IT/ITeS service export (e.g., the IT-services purpose code), not "family remittance" |
| Tax/withholding abroad | None withheld (gross paid) | N/A (export proceeds) |

A common real-world trap is receiving foreign-currency proceeds but having the bank **mis-code** them as **"family/home remittance"** (a code like 9471) when, for a genuine service-exporter, they should be coded as **IT/ITeS services export** (e.g., 9186). Wrong coding undermines a 154A claim. For a salaried person this is moot — but it's exactly the kind of detail that signals which regime the user is really in.

---

## The Pakistan–Germany tax treaty <a name="dtt"></a>

Pakistan and Germany have a **Double Taxation Treaty** (the long-standing 1994 convention, with a revised convention signed in 2025). Under the standard OECD-model **employment income** article, salary is taxable in the country **where the employment is exercised**. Since this user exercises the employment **in Pakistan**, the treaty **leaves the taxing right with Pakistan** — it does not move the income offshore or make it exempt.

The treaty becomes relevant mainly **if Germany also taxes the same income** (it generally won't, for work done in Pakistan by a Pakistan resident). If double taxation ever arose, relief would come via **Section 103 / the treaty's elimination-of-double-taxation article** (a foreign tax **credit**, not an exemption). For the present facts — no German tax withheld — the treaty changes nothing about the Pakistani filing.

---

## Foreign remittances and the Section 111(4) shield <a name="remittance-shield"></a>

Separate from how salary is *taxed* is how **money entering Pakistan from abroad** is *treated for source-of-funds questions*:

- **Section 111(4)** provides that **foreign remittances brought in through normal banking channels and encashed** into rupees are **not questioned as to source**, up to a limit. The Finance Act 2023 raised this limit from **Rs. 5 million** to the **rupee equivalent of US$100,000 per tax year** (per the SECP Commissioner before the Senate Standing Committee on Finance). Amounts above the limit can be added to taxable income.
- **Keep the bank's encashment/credit certificate** for remittances — it's the evidence the inflow came through proper channels.

**Important framing:** the 111(4) shield is about **unexplained-income protection for remittances/gifts**, *not* a way to make genuine **salary** tax-free. For this user, the salary is taxable regardless; 111(4) is only relevant to the **wealth-statement reconciliation** if any *additional* foreign money (a gift, a transfer) arrives and needs to be shown as a clean inflow (see `04-wealth-statement.md`).

---

## PKR conversion and which figure to declare <a name="pkr"></a>

- If the salary is **already credited in PKR** (this user), declare the **actual PKR received** (sum of credits across the tax year), corroborated by bank statements. No conversion needed.
- If any amount is received in **foreign currency**, convert to PKR at the **State Bank of Pakistan rate** applicable on the relevant date(s). (Verify the exact statutory conversion basis against the Ordinance/rules for the year; do not assert a specific section number without checking.)

---

## Foreign Income & Assets Statement (Section 116A) <a name="116a"></a>

Section 116A requires a **separate Foreign Income & Assets Statement** if the person has **foreign income ≥ US$10,000** or **foreign assets ≥ US$100,000** in the tax year. Two points:

1. Because this user's salary is **Pakistan-source** (not foreign income), it is reported under the **Salary** head — the 116A statement is about genuinely **foreign** income/assets.
2. If the user *also* holds **foreign assets** (e.g., a foreign bank account, foreign investments) above the threshold, the 116A statement becomes due **in addition** to the normal return and wealth statement. Ask the user whether they hold foreign assets; if yes and above threshold, flag the extra filing.

---

## What the skill must tell the user (the caveat block) <a name="caveat"></a>

Whenever the foreign-salary question is in play, surface this honestly:

> **Default position (well-supported):** Your German-employer salary, for work you do from Pakistan and are paid for in PKR, is **Pakistan-source salary** under Section 101 and is taxed at **normal salaried slab rates** — declared under "Income from Salary." Section 102's foreign-salary exemption doesn't apply (the work is exercised in Pakistan and no German tax was withheld), and the 0.25%/1% IT-export final-tax regime is meant for **independent service-exporters/freelancers**, not employees.
>
> **Where it could differ:** If your relationship is genuinely **independent service provision** (you invoice for services under a services/consultancy contract, bear your own costs, no employee benefits), the IT-export regime *might* apply — which is dramatically cheaper — but it requires PSEB registration (for 0.25%), correct bank purpose coding, and proper repatriation, and using it while you're really an employee is a **reclassification risk** with penalties.
>
> **Because this single decision can change your tax by an order of magnitude and your audit exposure, confirm your classification with a qualified tax advisor before filing if there's any doubt.** The skill defaults you to the safe, defensible salaried treatment.
