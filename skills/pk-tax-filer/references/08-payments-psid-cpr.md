# 08 — Payments: PSID and CPR

> Any tax due (the year's tax payable, or the Section 182A ATL surcharge) is paid by generating a **PSID** and paying it through a bank channel, which produces a **CPR** that attaches to your filing. This file is the mechanics.

## Table of contents
- [The two acronyms](#acronyms)
- [Generating a PSID in IRIS](#generate)
- [Paying the PSID](#pay)
- [The CPR and how it links back](#cpr)
- [Sequencing: pay before you submit](#sequencing)
- [Troubleshooting](#troubleshooting)

---

## The two acronyms <a name="acronyms"></a>

- **PSID — Payment Slip ID.** A computer-generated payment voucher/ID (commonly a 9-digit number) created in IRIS that tells the banking system *what* you're paying (which tax, which year, how much). You generate it **before** paying.
- **CPR — Computerized Payment Receipt.** The official receipt the system issues **after** the bank confirms your payment. The CPR is the proof of payment and is what links the money to your return/surcharge inside IRIS.

Flow: **generate PSID → pay PSID at a bank channel → CPR is issued → CPR reflects against your filing.**

---

## Generating a PSID in IRIS <a name="generate"></a>

1. Log into **iris.fbr.gov.pk**.
2. Go to **e-Payments** (you can also reach it via **eFile → e-Payments → Create Payment → Income Tax Annual Return**, or the relevant payment-creation path).
3. Choose the **payment type / tax head**:
   - For the **year's tax payable** on the return → **Income Tax** (annual return).
   - For the **ATL late-filer surcharge** → **Income Tax**, payment nature **"Misc"** labelled **Surcharge for ATL (Section 182A)** (see `07-atl-deadlines-surcharge.md`).
4. Select the **Tax Year**, enter the **amount**, and confirm the details.
5. **Generate** the payment. IRIS produces a **PSID** (note the number). The PSID is valid for payment through the channels below.

---

## Paying the PSID <a name="pay"></a>

Pay the PSID via any of these (all settle to FBR through the **1LINK/ADC** rails):

- **Internet / mobile banking:** go to **Bill Payments → Government / FBR / Tax Payments**, enter the **PSID** as the consumer/reference number, verify the amount, and pay. *(Some apps require prefixing the biller code, e.g., entering `999999` before the PSID under the 1Bill/FBR biller — follow the app's FBR/PSID instructions.)*
- **ATM:** use the bank's **Bill Payment / FBR** option and enter the PSID.
- **Mobile wallets (Easypaisa / JazzCash):** use their **FBR / tax payment** flow and enter the PSID.
- **Over the counter:** present the PSID at a designated branch (NBP and most commercial banks) and pay by cash/cheque.

---

## The CPR and how it links back <a name="cpr"></a>

- On successful payment, the system generates the **CPR (Computerized Payment Receipt)**, usually reflected in IRIS **within 24 hours** (often much sooner).
- For a **return**, the CPR appears against your **tax payable** so the balance shows as paid, letting you submit.
- For the **ATL surcharge**, the CPR records the 182A payment, after which your ATL status flips to active (as a late filer) on the next update.
- Keep/print the CPR — it's your payment proof.

---

## Sequencing: pay before you submit <a name="sequencing"></a>

The order matters:

1. Complete the return and **wealth reconciliation** so the **tax payable** figure is final.
2. **Generate the PSID** for that exact amount and **pay** it.
3. Wait for the **CPR** to reflect against the return (so the payable shows cleared).
4. **Submit** the return (PIN verification).

You generally **cannot submit a return that still shows an unpaid balance**. For the **ATL surcharge**, the sequence is: **file the return first**, then pay the **182A** PSID to be added to the list.

---

## Troubleshooting <a name="troubleshooting"></a>

| Problem | Likely cause / fix |
|---------|--------------------|
| PSID not accepted in the banking app | Wrong biller selected, or missing the FBR/1Bill prefix; use the app's dedicated **FBR/PSID** option and re-enter |
| Paid but CPR not showing in IRIS | Allow up to 24 hours; refresh; if still missing, keep the bank confirmation and check the **e-Payments** ledger / contact the bank with the PSID |
| Amount mismatch | Regenerate the PSID for the exact tax-payable figure; don't pay a stale/old PSID with a different amount |
| Can't submit return despite paying | Confirm the **CPR is reflected** and the **wealth reconciliation balances**; both gates must be clear |
| Late-filer status not updating after surcharge | Confirm the **return for that year is filed**, the **182A CPR** is recorded, then wait for the next **Monday** ATL update; verify via SMS to **9966** |
