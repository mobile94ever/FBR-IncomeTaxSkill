# Email templates

Two ready-to-send, GENERIC email templates for the two correspondence tasks that
come up most often when filing an s154A IT/ITeS-export return alongside local
salary:

1. **Bank PRC request** — ask your authorized-dealer (AD) bank for Proceeds
   Realization Certificates (PRCs) and the purpose code of each inward
   remittance from your foreign client.
2. **Employer withholding email** — ask a current/former employer to (a) fix a
   *duplicate* s149/s165 withholding statement that doubled your pre-filled
   salary-tax credit in IRIS, and (b) confirm the salary certificate total
   includes final-month/settlement pay.

Everything in `[square brackets]` is a placeholder — replace it before sending.
No real names, CNICs, NTNs, account numbers, or rupee figures appear here.

> **Caveat.** These are administrative/correspondence templates, not formal
> tax or legal advice. For the high-stakes or ambiguous calls (classification
> as s154A vs salary, soft gift/opening-wealth figures, any notice or back-year,
> large-refund sign-off) engage a tax advisor. See the SKILL overview and the
> sibling reference files.

---

## Why each email matters (one line each)

- **PRC request.** PRCs prove your export proceeds were repatriated through
  banking channels — a condition for s154A final-tax status — and reveal the
  **purpose code** of each receipt (export-of-services vs plain/home
  remittance). That purpose code is exactly why some inflows were withheld at
  1% and others were not, which is the root of the "1% shortfall but still a net
  refund" pattern. See `references/05-entering-income-and-final-tax.md` and
  `references/08-attributes-attachments-submission.md` (PRCs live in your offline audit-defence
  file, not in an IRIS upload slot).
- **Employer email.** If the employer filed its s165 withholding statement
  **twice**, IRIS may pre-fill your s149 salary-tax credit at **double** the
  true figure. You must claim the **true** (CPR-backed) amount, never the
  doubled pre-fill — see `06-adjustable-tax-credits.md`. Getting the employer to
  revise/withdraw the duplicate at source is the clean fix, but it is **not a
  filing blocker**: you claim the true amount regardless.

---

## Template 1 — Bank PRC + purpose-code request

**When to send:** after you have listed every foreign inward remittance for the
tax year (1 Jul – 30 Jun) from your bank statements. Request **one PRC per
foreign receipt**.

**Send to:** your AD bank's branch / trade-services / remittances desk
(the email that issues PRCs — ask the branch if unsure).

> **Important:** quote the **account number / IBAN that was valid AT THE TIME of
> the receipts**. If your account or IBAN later changed, the bank ties PRCs to
> the account that actually received the funds — use the *old* number for older
> receipts. (This mirrors the wealth-statement rule of using the snapshot-date
> IBAN; see `assets/wealth-statement-worksheet.md`.)

---

**Subject:** Request for Proceeds Realization Certificates (PRCs) and purpose
codes — export of IT/ITeS services — A/C [your account no.] — [Your Name]

> To: [bank trade-services / remittances email]
> Cc: [your relationship manager, if any]

Dear Sir/Madam,

I am an account holder with [your bank], maintaining the account detailed below.
During the tax year [e.g. 1 July 20XX – 30 June 20XY] I received several inward
remittances from my foreign client on account of **export of computer software /
IT services / IT-enabled services (ITeS)**.

For my income-tax filing with the FBR under **section 154A** of the Income Tax
Ordinance, 2001, I request the following for each remittance listed below:

1. A **Proceeds Realization Certificate (PRC)** confirming realization of the
   proceeds through banking channels.
2. The **purpose code and nature** recorded for each inflow (i.e. whether it was
   booked as **export of services** or as a **home/personal remittance**), and
   the amount of **withholding tax, if any, deducted under section 154A** (FBR
   collection code 64070201 — please confirm) on each.

**Account / customer details**

| Field | Detail |
|---|---|
| Account holder name | [Your Name] |
| CNIC | XXXXX-XXXXXXX-X |
| Account number (valid at time of receipts) | [account no.] |
| IBAN (valid at time of receipts) | PKXXBANK[XXXXXXXXXXXXXXXX] |
| Account type | [e.g. Current / Savings] |
| Branch | [branch name / code, if required] |

**Remittances for which PRCs are requested**

| # | Value date | Amount (foreign ccy) | Amount credited (PKR) | Remitter / foreign client | Bank reference no. |
|---|---|---|---|---|---|
| 1 | [DD-MMM-20XX] | [        ] | [        ] | [your client] | [ref] |
| 2 | [DD-MMM-20XX] | [        ] | [        ] | [your client] | [ref] |
| 3 | [DD-MMM-20XX] | [        ] | [        ] | [your client] | [ref] |
| 4 | [DD-MMM-20XX] | [        ] | [        ] | [your client] | [ref] |
| 5 | [DD-MMM-20XX] | [        ] | [        ] | [your client] | [ref] |

*(Add or remove rows so there is one line per foreign receipt in the tax year.
If you are unsure of a reference number, the value date and amount are enough for
the bank to locate the transaction.)*

Please advise any charges and the expected turnaround time. I am happy to submit
any branch form or provide further identification required. Kindly send the PRCs
to this email address and confirm whether physical/stamped originals can be
collected from the branch.

Thank you for your assistance.

Regards,
[Your Name]
CNIC: XXXXX-XXXXXXX-X
[Phone] | [Email]

---

**Notes for your own file (do not send):**
- Keep every PRC in your **offline audit-defence file** — there is no IRIS slot
  to pre-attach them on this form (see `references/08-attributes-attachments-submission.md`).
- The PRC purpose code is your evidence for the **gross-proceeds income figure**:
  your s154A income is the **sum of ALL foreign receipts** in the year, not just
  the ones the bank withheld on. See `references/05-entering-income-and-final-tax.md` and run
  `scripts/pk_export_tax.py` to total proceeds and compute the 1% / 0.25%.
- If a receipt came in as a plain home remittance with **no** 154A deduction,
  that is normal — the PRC documents it, and the resulting 1% shortfall
  typically nets against over-withheld salary into your refund.

---

## Template 2 — Employer withholding correction + settlement-pay confirmation

**When to send:** when IRIS shows your **Salary u/s 149** adjustable-tax credit
pre-filled at roughly **double** the figure on your salary certificate / CPR,
and/or you want written confirmation that the certificate total includes your
final-month or full-and-final settlement pay.

**Send to:** the employer's **payroll / HR / finance** team (whoever files the
s165 withholding statement and issues the salary certificate).

> **Important:** This email is a **clean-up at source**, not a blocker. You file
> your return claiming the **true** salary-tax figure shown by the **CPR / actual
> deposits**, regardless of whether the employer has fixed the duplicate yet —
> see `06-adjustable-tax-credits.md`. A self-revision of the s165 statement
> generally has a limited window (commonly ~60 days; **verify the current FBR
> position**); after that it may need a formal condonation or a field-office
> correction, which is the employer's responsibility, not yours.

---

**Subject:** Request to correct duplicate income-tax withholding statement &
confirm salary certificate — [Your Name], CNIC XXXXX-XXXXXXX-X — TY [20XX–20XY]

> To: [payroll / HR / finance email]

Dear [Payroll/HR Team / Name],

I hope you are well. I was [employed / am employed] with [your employer] during
the tax year [20XX–20XY]. While preparing my income-tax return on FBR IRIS, I
noticed an issue with the salary withholding (section 149 / section 165) reported
for me, and I would be grateful for your help on two points.

**1. Duplicate withholding statement (figure appears doubled in FBR records)**

My FBR record / IRIS pre-filled **Salary u/s 149** credit shows approximately
**double** the income tax actually deducted from my salary per my salary
certificate and the CPR (the actual tax deposited). This typically happens when
a periodic **section 165 withholding statement is filed twice** for the same
period.

Could you please:

- Check whether the section 165 statement(s) for tax year [20XX–20XY] were filed
  **more than once** for my CNIC, and
- **Revise / withdraw the duplicate** at source so the FBR record reflects the
  **correct, single** amount of tax actually deducted and deposited.

For reference, my correct figures per my salary certificate / CPR are:

| Field | Amount (PKR) |
|---|---|
| Total salary paid for the year | [ ] |
| Income tax actually deducted & deposited (u/s 149) | [ ] |

*(I am claiming only this true, CPR-backed amount on my return.)*

**2. Salary certificate — please confirm final-month / settlement pay is
included**

Please also confirm that the **salary certificate** issued to me for tax year
[20XX–20XY] **includes** my [final-month salary / full-and-final settlement /
leave encashment / any arrears] paid on or before 30 June [20XY], so that the
certificate total matches the amount actually credited to me during the tax year.
If anything is missing, kindly issue a **corrected/updated salary certificate**.

I appreciate your prompt assistance, as this affects my filing. Please let me
know if you need any details from my end (CNIC, employee ID, period of
employment, or the salary certificate reference).

Thank you very much.

Regards,
[Your Name]
[Employee ID, if any]
CNIC: XXXXX-XXXXXXX-X
[Phone] | [Email]

---

**Notes for your own file (do not send):**
- If the employer cannot or will not revise in time, you **still claim the true
  (lower) CPR-backed amount** in IRIS. If the s149 field is **editable**, enter
  the true figure (an "auto-populated… change may require evidence" prompt may
  appear — press **Yes**; your salary certificate + CPR ARE the evidence). If
  the field is **locked**, the duplicate must be revised at source before the
  credit can be corrected — see `06-adjustable-tax-credits.md`.
- This is **low priority** and **not a filing blocker** — file on time and claim
  the correct amount.
- Keep the salary certificate, the CPR/deposit proof, and this email thread in
  your **offline audit-defence file** (`references/08-attributes-attachments-submission.md`).
- Field/section CODES, statement-revision windows, and CPR collection codes can
  drift between form versions and tax years — **verify the current FBR position**
  for your tax year before relying on any number above.
