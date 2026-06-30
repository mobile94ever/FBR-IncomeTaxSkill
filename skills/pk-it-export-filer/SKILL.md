---
name: pk-it-export-filer
description: >-
  End-to-end guide and toolkit for a Pakistani RESIDENT INDIVIDUAL filing an income-tax return that
  includes FOREIGN-CLIENT IT / IT-enabled / computer-software EXPORT income taxed under SECTION 154A
  (1% non-PSEB or 0.25% PSEB FINAL tax) — typically COMBINED with local-employer SALARY (normal-tax
  slabs) — on FBR IRIS, including on a 114(4) on-notice basis, with the mandatory Wealth Statement
  (Section 116), claiming withholding credits (s149 salary, s236Y foreign-card tax, s236 phone/internet,
  s234 vehicle token tax), resolving a refund, and getting onto the Active Taxpayer List (ATL). Use this
  whenever a freelancer, independent IT contractor, or remote developer who exports services to a foreign
  client needs to file in Pakistan; when foreign IT-export income must be classified as s154A final tax
  versus salary versus normal business; when entering s154A export in IRIS (Business > Other Revenues +
  the Fixed/Final Tax schedule); when reconciling a wealth statement to a zero gap; when an employer's
  duplicate withholding statement doubles a pre-filled credit; when handling an FBR notice or deciding
  which back-year returns to file; or when claiming an income-tax refund and ATL status. This is MORE
  SPECIFIC than the generic salaried-filer skill — reach for it whenever s154A IT/software export income
  is in play, even if the person also has salary. Keywords: 154A, IT export, IT-enabled services, ITeS,
  software export, freelancer tax Pakistan, remote developer, foreign client, PSEB, export of services,
  final tax, FBR, IRIS, NTN, wealth statement, ATL, 114(4) notice, refund, PRC, 236Y, 65F.
---

# Filing a Pakistani Return with §154A IT/Software-Export Income (often + Salary)

This skill turns the **specific, recurring case** of a resident individual who **exports IT / IT-enabled / software services to a foreign client** — and frequently *also* drew **local salary** the same year — into a guided, end-to-end IRIS filing, with the field-level mechanics, the recurring gotchas, ready worksheets, email templates, and a calculator.

> **How this differs from the generic `pk-tax-filer` skill.** That skill defaults a foreign-employer salaried worker to the *safe normal-slab salary* treatment. **This skill is for the other branch:** the person is a genuine **independent service-exporter** (consulting/services contract, own costs, no employee benefits) whose foreign receipts qualify for the **§154A final-tax regime** — and who often has *both* a §154A export stream *and* a normal-tax salary stream in the same tax year, taxed two different ways on one return. If you are unsure which branch applies, read `references/02-income-classification-154a.md` **first** — it is the highest-stakes decision in the whole filing.

---

## The shape of this case (what makes it distinct)

1. **Two income streams, two tax regimes, one return.** Local salary → **normal slab tax (NTR)**, declared under *Income from Salary*. Foreign IT-export → **§154A final tax** (1% non-PSEB / 0.25% PSEB), declared under *Business → Other Revenues* and the *Fixed/Final Tax* schedule. They never mix in the computation.
2. **Usually a refund, not a payment.** A local employer over-withholds salary tax through the year; the §154A export tax is tiny (1%). Net result is typically a **refund** — which means an audit-aware, well-evidenced filing and a *separate* refund-claim step.
3. **The wealth statement (§116) must reconcile to exactly zero**, and its softest line — *family support / gifts given* — is where most filings are weakest.
4. **Often filed late and/or on an FBR notice (114(4))**, by a **first-time filer**, which raises the audit profile and triggers ATL surcharge + back-year questions.

Read `references/01-profile-and-concepts.md` to confirm the person fits this profile and to lock the core concepts (filer vs NTN vs ATL, tax-year naming, receipt basis, residence).

---

## The end-to-end workflow

Walk these stages in order. Load the reference file named at each stage; use the asset/worksheet and the calculator where noted. **Read the reference before advising on that stage** — FBR rules, slabs, codes, and form layouts drift, and the references carry the current, sourced detail and the field-level map.

1. **Confirm the profile & concepts** — `references/01-profile-and-concepts.md`.
2. **Resolve income classification (do this first).** Is the foreign income genuinely **§154A IT-export final tax**, or is it salary/normal business? PSEB 0.25% vs 1%? Pakistan-source (no §116A) confirmation? — `references/02-income-classification-154a.md`.
3. **Gather documents & pull FBR data.** Salary certificate, foreign services contract, bank statements (full-year + 30-June snapshots), the **CPR / "Payment Details" ledger** and **Maloomat / Taxpayer Profile** from IRIS, withholding certificates (telco/internet §164, vehicle token slip), **PRCs** from banks — `references/03-documents-and-data-sources.md` + `assets/filing-checklist.md`.
4. **Compute income, tax & credits** before touching the form — `scripts/pk_export_tax.py` + `assets/income-credits-worksheet.md`.
5. **Pick the IRIS form / handle the notice.** 114(1) voluntary vs 114(4) on-notice (Task 2113); confirm the form carries Adjustable Tax + Fixed/Final Tax + Wealth Statement — `references/04-iris-form-and-notice.md`.
6. **Enter the income & final tax.** Salary head; §154A export under *Business → Other Revenues → Others* (final-tax column) **and** the *Fixed/Final Tax* §154A line — `references/05-entering-income-and-final-tax.md`.
7. **Enter adjustable-tax credits & catch the duplicate.** s149 salary (watch the **doubled pre-fill**), s236Y, phone, internet, s234 vehicle — claim only what is genuinely yours and deposited — `references/06-adjustable-tax-credits.md`.
8. **Build & reconcile the Wealth Statement (§116) to a zero gap** — assets, expenses, the family-support/gift handling, opening wealth — `references/07-wealth-statement-and-reconciliation.md` + `assets/wealth-statement-worksheet.md` + the calculator's `reconcile` mode.
9. **Attributes, attachments, submit.** Sector/residence; what the Attachment tab actually accepts; Verification + PIN; confirm both 114 + 116 in Completed Tasks — `references/08-attributes-attachments-submission.md`.
10. **Refund, surcharge & ATL.** §182A late-filer surcharge → ATL; the refund does **not** arrive automatically (Section 170 application) — `references/09-refund-atl-and-aftermath.md`.
11. **Risks, back-years & the advisor.** Audit-defence file; which prior years to file vs leave; notices; when (and what) to hand an advisor — `references/10-risks-backyears-and-advisor.md`.

`references/11-iris-field-and-code-reference.md` is the consolidated field/label/code map to consult at any point.

---

## The critical decision: is the foreign income §154A export?

This is the make-or-break call (full reasoning in `references/02`). In short:

> **§154A applies** to **export of computer software, IT services, or IT-enabled services** by a person providing them as an **independent service-exporter** (services/consulting contract, invoices, own costs, no employee benefits), where proceeds are **realized into Pakistan through banking channels**. Tax is **FINAL** at **1%** (not PSEB-registered) or **0.25%** (PSEB-registered). The bank (authorized dealer) deducts at realization. FBR's CPR labels these receipts *"Export of Services u/s 154A."*
>
> **It does NOT apply** to a genuine **employee** of a foreign company (that is Pakistan-source *salary* at normal slabs — see the generic skill), and the cheaper 0.25% rate requires **PSEB registration**.
>
> **Source nuance:** foreign-*client* income for work performed **in Pakistan** is **Pakistan-source business income** (§101) and §154A is a domestic "export-from-Pakistan" regime — so a **§116A Foreign Income & Assets Statement is generally NOT triggered** (that needs genuine foreign-source income or foreign assets above the threshold).
>
> **Because misclassifying this can change the tax by an order of magnitude and the audit exposure, confirm the call with a qualified advisor where there is any doubt.**

---

## Cross-cutting principles to apply

- **Read the stage's reference before advising** — don't rely on memory for slabs, rates, section numbers, or IRIS field codes; they change and the references carry the sourced current position.
- **The income figure is GROSS proceeds *received* in the year (all receipts), not just the ones a bank withheld tax on.** Banks often skip §154A deduction when an inflow isn't purpose-coded as IT export — that creates a 1% *shortfall*, which usually nets against an over-withheld salary into a refund. Never under-declare income to the CPR-withheld subset.
- **Claim only credits backed by an actual deposit or §164 certificate.** Pull the CPR ledger *and* Maloomat to catch everything; **remove** any auto-populated credit you can't substantiate or don't own (e.g., a phone number that isn't yours).
- **Watch the employer's duplicate withholding** — IRIS may pre-fill the salary §149 credit at *double* the real figure if the employer filed its statement twice. Claim the true, CPR-backed amount; fix the duplicate at source where possible.
- **The wealth reconciliation must net to zero** or IRIS blocks submission — validate with `scripts/pk_export_tax.py reconcile` before touching the form, and **never plug the gap with fake cash**. The family-support/gift line is the softest number — **anchor it to real bank transfers**, and treat household-running money as *expense*, not gift.
- **Don't assert IRIS numeric codes as gospel** — navigate by stable field labels and trust the live screen (`references/11`).
- **Don't hard-code the deadline, slab table, or PSEB-rate sunset** — check the current FBR notification for the tax year in question.
- **A filed return is revisable** under §114(6); and **being on the ATL *is* being a filer** — registration (NTN) alone is not.
- **This skill is preparation guidance, not formal tax or legal advice.** For the classification call, an FBR notice, back-year strategy, the soft gift/opening-wealth figures, or any large refund, **recommend a qualified advisor's sign-off before submission** — and flag it rather than quietly adopting a risky position.

---

## Assets & calculator

- `assets/filing-checklist.md` — document & data checklist (give it to the user to fill).
- `assets/income-credits-worksheet.md` — work out the two income streams, tax, and every withholding credit before entering IRIS.
- `assets/wealth-statement-worksheet.md` — assets, expenses, and the reconciliation, structured to hit zero.
- `assets/advisor-handoff-template.md` — a one-page brief that hands an advisor the whole return + the open questions + the back-year issue.
- `assets/email-templates.md` — ready emails for **bank PRC requests** and the **employer duplicate-withholding / settlement confirmation**.
- `scripts/pk_export_tax.py` — dependency-free Python: computes salary slab tax + §154A export tax (1%/0.25%), nets withholding to a refund/payable, and checks the wealth reconciliation gap. Run `python pk_export_tax.py --help`.
