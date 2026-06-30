# 09 — Refund, ATL & After Filing

> You have submitted the 114 return **and** the embedded 116 Wealth Statement (see `08-attributes-attachments-submission.md` if you have not). This file is everything that happens **after** the green submission: getting onto the Active Taxpayer List (ATL), collecting your refund, and the penalty/revision questions that crop up for a late, first-time, net-refund s154A export filer.
>
> **Standing caveat:** this is preparation guidance, not formal tax or legal advice. For a large refund, a late-filing penalty argument, or any FBR notice, get an advisor to sign off (see `10-risks-backyears-and-advisor.md`).

## Table of contents
- [The aftermath at a glance](#glance)
- [Step 1 — s182A late-filer surcharge to reach the ATL](#182a)
- [Step 2 — Generate the surcharge PSID (e-Payments walkthrough)](#psid)
- [Step 3 — Pay the PSID](#pay)
- [Step 4 — ATL mechanics: when you become a "filer"](#atl)
- [Step 5 — The refund does NOT auto-arrive: set IBAN + file s170](#refund)
- [The s182 late-filing penalty (usually Rs 0 on a refund return)](#182)
- [Optional hygiene: pay the 1% export shortfall by PSID](#shortfall)
- [You can still fix it: s114(6) revision](#revise)
- [Aftermath checklist](#checklist)

---

## The aftermath at a glance <a name="glance"></a>

| Task | Who triggers it | Cost / outcome | Deadline |
|------|-----------------|----------------|----------|
| **s182A ATL surcharge** | Only if you filed **late** and want ATL status | Flat fee (see below); puts you on the ATL | Pay anytime; ATL flips on the next Monday update |
| **s170 refund application** | You (refund never auto-deposits) | Releases your over-withheld salary tax to your bank | Within **2 years** of filing/assessment (verify) |
| **s182 late-filing penalty** | FBR may raise it | Usually **Rs 0** on a net-refund return | n/a (defensive) |
| **s114(6) revision** | You, if you spot an error | Corrects the filed return | 60 days voluntarily, else Commissioner approval (verify) |

Two different "late" charges that people confuse — keep them separate:
- **s182A surcharge** = the *flat fee to get back on the ATL* after a late filing. Certain.
- **s182 penalty** = the *late-filing penalty* keyed off net tax payable. On a refund return, usually nil.

---

## Step 1 — s182A late-filer surcharge to reach the ATL <a name="182a"></a>

If you filed **after** the due date (or FBR-extended date) for the latest tax year, your name is **not** automatically on the ATL. Section 182A lets you buy your way back on by paying a **flat surcharge** — it is **not** income-based and is **separate** from the s182 penalty.

| Taxpayer type | s182A ATL surcharge (PKR) |
|---------------|--------------------------:|
| **Individual** | **1,000** *(historic figure)* |
| Association of Persons (AOP) | 10,000 *(historic figure)* |
| Company | 20,000 *(historic figure)* |

> **VERIFY THE CURRENT AMOUNT FOR YOUR TAX YEAR — this number is moving.** The Finance Bill 2026 proposed raising the **individual** ATL-restoration surcharge from **Rs 1,000 to Rs 25,000** (with corresponding increases for AOPs/companies). Whether and from which tax year that applies depends on the enacted Finance Act and FBR's notification. **Confirm the live figure on the IRIS e-Payment "Amount" screen / FBR notification before paying.** The mechanics below are unchanged regardless of the rupee figure.

FBR is explicit: **only after the surcharge is paid does a late filer's name become part of the ATL.** Activation typically reflects on the next weekly (Monday) update; the CPR attaches within ~24 hours of payment.

If you filed **on time** (by the due/extended date), skip Steps 1–3 entirely — you are on the ATL for free as an active filer.

---

## Step 2 — Generate the surcharge PSID (e-Payments walkthrough) <a name="psid"></a>

The surcharge is paid like any other tax: generate a **PSID** (Payment Slip ID) in IRIS, then pay it.

**IRIS click-path** *(labels/codes drift — verify on the live screen):*

1. Log in to IRIS → **e-Payments** (top menu).
2. Tax Type / Payment Type: **Income Tax**.
3. Tax Payment Nature / head: **"Misc"** (Miscellaneous).
4. Tax Payment Section: select **"Surcharge for ATL u/s 182A"** *(exact label may read "Surcharge u/s 182A" — confirm on the live form)*.
5. **Tax Year:** the tax year whose ATL you are joining (e.g. for the return you just filed).
6. **Amount:** the current flat surcharge (see the verify note above — historically Rs 1,000 for an individual).
7. The **e-Payment particulars** (name, CNIC/NTN, address, etc.) are **pulled from your registration profile and are READ-ONLY** here. To load them you must **complete the captcha and press Search** — the screen populates from the profile; you cannot type over these fields.
8. **If the address (or another particular) is blank or wrong,** IRIS will not let you proceed. Fix it at the source first: **update Form 181 (Registration / "Modify Registration")** with a complete address, save, then return to e-Payments and re-run the captcha+Search. (Form 181 registration mechanics are in the generic `pk-tax-filer` skill → `02-registration-iris.md`.)
9. Generate the **PSID**. Note the PSID number.

---

## Step 3 — Pay the PSID <a name="pay"></a>

The PSID is a bill you can pay through almost any channel:

- **Bank app / internet banking / ATM:** go to **Bill Payments → FBR / Government / "Federal Board of Revenue"** → enter the **PSID** → confirm the amount → pay.
- **Easypaisa / JazzCash / mobile wallet:** **Bill Payments → FBR/Government** → enter the **PSID**.
- **Over the counter** at a designated branch (NBP etc.) with the printed PSID.

After payment a **CPR** (Computerized Payment Receipt) is generated and attaches to your profile in roughly **24 hours**. You do **not** re-file anything — paying the surcharge is the whole action.

> Full PSID/CPR mechanics (shared with the salary-tax payment flow) are in the generic skill's `pk-tax-filer/references/08-payments-psid-cpr.md`. This file only adds the s182A-specific selections above.

---

## Step 4 — ATL mechanics: when you become a "filer" <a name="atl"></a>

- **ATL = filer.** Being on the **Active Taxpayer List** is what makes you a *filer* for withholding purposes. **Holding an NTN alone is NOT being a filer** — an NTN is just registration.
- **Weekly refresh:** the ATL updates **every Monday**. A surcharge paid mid-week shows up on the following Monday's list.
- **Annual reset:** a fresh ATL is issued on **1 March** each year, based on returns for the tax year ended the previous **30 June**, and is then updated weekly. (So filing late for last year + paying s182A still gets you listed; you are not locked out until next March.)
- **Verify your status** — pick any:
  - **SMS:** text **`ATL [your 13-digit CNIC without dashes]`** to **9966** → expect a reply containing **"Active"**.
  - The **ATL status check** page on the FBR website (enter CNIC/NTN).
  - The **ATL download** (FBR publishes the full list each week).
- **CNIC format placeholder:** `XXXXX-XXXXXXX-X` (send to 9966 **without** the dashes).

> Re-verify a couple of days after payment. If you are still "Inactive" after the next Monday update, confirm the CPR posted (it should within 24h) and that the surcharge was booked against the correct **tax year**.

---

## Step 5 — The refund does NOT auto-arrive: set IBAN + file s170 <a name="refund"></a>

Your s154A export return typically nets to a **refund** because the local employer **over-withheld salary tax** under s149, and that over-withholding offsets the (often small) 1% export shortfall in IRIS's single netted computation (see `05-entering-income-and-final-tax.md` and `06-adjustable-tax-credits.md`). **Example only:** salary tax over-withheld ≈ PKR 150,000, export 1% shortfall ≈ PKR 50,000 → net **refund ≈ PKR 100,000** (illustrative round numbers — your figures differ).

**Critical: a refund shown on the return is NOT paid out automatically.** It sits as an unutilised **credit** until you actively claim it. Two steps:

### 5a — Set a Primary bank account with full IBAN in your profile
1. IRIS → **Registration / Profile** (Form 181 / "Modify Registration") → **Bank Account** section.
2. Add your account, enter the **full IBAN** (placeholder format `PKXXBANK0000000000000000`), and mark it **Primary**.
3. Use an account in **your own name** at **[your bank]**. Save. *(IRIS cannot pay a refund into an account that is not set as Primary in the profile.)*

### 5b — File a Section 170 refund application
1. IRIS → **Declaration** menu → **"170 (Application for refund of tax paid in excess)"** → select the **tax year**.
2. The application draws the refundable amount from your filed return; complete and **submit**.
3. **Time limit: within 2 years** of the date of filing/assessment **or** the date the tax was paid, whichever is later **(verify the current limit for your year)**. File promptly.
4. The Commissioner is required to pass an order within **45 days** of a refund application **(verify)**. In practice processing varies; status is checked with your **Regional Tax Office (RTO)**.

> **Fallback — carry-forward:** if you do not (or cannot yet) file the s170 application, the excess generally **carries forward** as a credit against future tax. That is a fallback, not the goal — you forfeit nothing by claiming, so file the s170 to actually receive the cash.

---

## The s182 late-filing penalty (usually Rs 0 on a refund return) <a name="182"></a>

Separate from the s182A ATL surcharge, **Section 182** is the **late-filing penalty**, and it is keyed off **net tax payable**:

- The headline penalty is a **per-day / percentage-of-tax-payable** amount with a **minimum**, but it **scales off tax payable**.
- On a **net-refund return there is no tax payable** — so under well-established "no loss of revenue" reasoning, the **most probable s182 exposure is Rs 0**. The percentage/per-day reductions also **lapse quickly**, which is another reason to **file ASAP**.
- **Budget only the certain cost: the flat s182A ATL surcharge.** Do not pre-pay an s182 penalty; if FBR ever raises one, the refund posture is your defence (and an advisor can respond).

> The s182 *minimum* and the s182A surcharge amounts are both moving targets in recent Finance Acts — **confirm the current FBR position for your tax year.** This is a good item for advisor sign-off if any tax was in fact payable.

---

## Optional hygiene: pay the 1% export shortfall by PSID <a name="shortfall"></a>

Because banks frequently **don't** withhold s154A on inflows that arrive as plain/home remittances (not purpose-coded as IT export), your CPR-backed 154A credit is often **less than the full 1%**, leaving a **1% shortfall "payable"** on the export line (see `06-adjustable-tax-credits.md`). IRIS **nets the whole computation**, so on a refund return this shortfall is simply **absorbed into the refund** — **no separate payment is required**.

**Optional only:** if you would prefer the **export line to self-balance** (so the Fixed/Final Tax schedule shows the full 1% paid rather than relying on the salary over-withholding to soak it up), you can pay the shortfall via a PSID:
- e-Payments → Income Tax → payment section **"Export of services u/s 154A"** *(collection code 64070201 — verify on the live form)* → Tax Year → amount = the unwithheld 1%.
- Then claim that CPR against the s154A line in the Fixed/Final Tax schedule.

This **raises your refund by the same amount** (you paid it, then claim it back) and is purely cosmetic for a net-refund filer. **It is NOT required.** Skip it unless you specifically want a clean, self-balancing export line.

---

## You can still fix it: s114(6) revision <a name="revise"></a>

Submitting is **not irreversible**. A filed return can be **revised under Section 114(6)**:
- **Voluntarily within 60 days** of filing (verify the current window), **or**
- Later **with the Commissioner's approval**.

So if you discover a missed credit, a wrong wealth-statement figure, or a duplicate-withholding error after submission (see `06-adjustable-tax-credits.md` on the employer's doubled s149 pre-fill), you can correct it. Keep your **offline audit-defence file** (salary certificate, CPR ledger, export contract, all receipts + PRCs, s164 certificates, opening-wealth pack, gift/transfer bank trail, Pakistan-source memo) ready so any revision or s177 query is answered in one response — see `10-risks-backyears-and-advisor.md` and `assets/wealth-statement-worksheet.md`.

---

## Aftermath checklist <a name="checklist"></a>

- [ ] Both the **114 return** and the embedded **116 Wealth Statement** show in **Completed Tasks**; the **filed PDF is downloaded/saved**.
- [ ] If filed late: **s182A surcharge** PSID generated (Misc → Surcharge for ATL u/s 182A → correct tax year → **current** amount verified) and **paid**.
- [ ] Form 181 **address** complete (fix first if the e-Payment particulars were blank).
- [ ] **ATL = Active** confirmed via SMS `ATL [CNIC]` to **9966** (allow until the next Monday update + ~24h for the CPR).
- [ ] **Primary bank account + full IBAN** set in the IRIS profile (your own account).
- [ ] **Section 170 refund application** filed for the tax year (within the **2-year** limit) — or a conscious decision to **carry forward**.
- [ ] **s182 penalty** considered: likely **Rs 0** on a refund return; only the s182A surcharge budgeted.
- [ ] Decide whether the optional **1% export shortfall PSID** is worth filing (not required).
- [ ] **Offline audit-defence file** assembled and stored; advisor sign-off obtained for the large refund.
- [ ] Diarise: re-verify ATL status before any major transaction; note the **1 March** annual ATL reset and next year's filing deadline.

> Reminder: this skill is a **preparation aid**, not formal tax/legal advice. Engage an advisor for the refund sign-off, any notice or back-year, and the soft gift/opening-wealth figures (see `10-risks-backyears-and-advisor.md`).
