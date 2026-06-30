# 02 — Registration: Getting Your NTN on FBR IRIS

> This is **Step 1** of becoming a filer. A salaried individual can complete this entirely online, free, with no visit to a tax office. Output of this step: an active IRIS login and a granted registration (your CNIC is now your activated NTN).

## Table of contents
- [Prerequisites and the SIM-in-own-name rule](#prerequisites)
- [Document and data checklist](#checklist)
- [The IRIS registration flow, step by step](#iris-flow)
- [Completing Form 181](#form-181)
- [Voluntary registration vs. a 114(4) notice](#voluntary-vs-notice)
- [Alternative channel: the Tax Asaan mobile app](#tax-asaan)
- [Maloomat: checking what FBR already knows about you](#maloomat)
- [Do you ever need to visit an RTO?](#rto)
- [Validation: how to know registration succeeded](#validation)

---

## Prerequisites and the SIM-in-own-name rule <a name="prerequisites"></a>

Two prerequisites trip people up before they even start:

1. **A mobile SIM registered in the user's own name (own CNIC).** IRIS sends a verification PIN by SMS and ties the account to that number. If the SIM is registered to a parent, spouse, or company, verification commonly fails. Advisors recommend the SIM be verified in the user's name and ideally active in their name for ~30 days. The user can check SIM ownership via the PTA system (SMS CNIC to **668**, which returns the number of SIMs registered against that CNIC).
2. **A personal email address used only by the user.** All credentials and future notices go here. Don't use a shared or employer-controlled mailbox the user might lose access to.

---

## Document and data checklist <a name="checklist"></a>

For a salaried individual, registration itself needs only identity + contact + a source of income. Gather:

- **CNIC** (13 digits, no dashes when entering as the registration number).
- **Mobile number** registered in own name.
- **Personal email**.
- **Residential address** matching a **utility bill** (electricity/gas/landline) — IRIS asks for property/address details to confirm residence.
- **Employer details.** For a Pakistani employer you'd enter the employer's NTN. For a **foreign employer** (this user's case — a German company), you enter the **employer's name and address**; there is no Pakistani NTN to provide for them. The source of income is still recorded as **"Salary."**
- **Bank account IBAN** (used later for the return / any refund; good to have ready).

> The heavier documents (salary certificate, bank statements, withholding certificates, asset details) are needed for **filing the return**, not for registration. See `09-checklist-mistakes.md` for the full filing checklist.

---

## The IRIS registration flow, step by step <a name="iris-flow"></a>

URL: **iris.fbr.gov.pk**

1. Open IRIS and choose **"Registration for Unregistered Person"** (the new-registration entry, sometimes labelled "New Registration").
2. Enter basic information: **CNIC**, **name exactly as printed on the CNIC**, **cell number**, **email**, and **address** fields.
3. Click **Submit**. IRIS generates **two separate verification codes**:
   - one **PIN sent by SMS** to the cell number, and
   - one **code sent by email**.
4. Enter **both** codes into the verification screen and click **Verify**.
5. On successful verification, IRIS emails and SMSes you a **password and a PIN**. These are your login credentials.
6. Return to **iris.fbr.gov.pk** and **log in** using your **CNIC as the User ID** and the **password** you just received. (Change the password to something memorable on first login.)

At this point you have an IRIS account but registration is not yet *granted* — there is a pending task to complete (Form 181).

---

## Completing Form 181 <a name="form-181"></a>

Form **181** is the "Form of Registration filed voluntarily." After logging in:

1. Open the **Draft** folder (left menu). You'll see a pending task titled **"181 (Form of Registration filed voluntarily)."**
2. Click it and choose **Edit**.
3. Complete the tabs:
   - **Personal** — CNIC, date of birth, contact, email, residential address (confirm everything matches the CNIC/utility bill).
   - **Property** — the address from your utility bill, to confirm where you reside. (For a tenant, the residence address still goes here; ownership is a separate matter handled in the wealth statement.)
   - **Link / Source of income** — add a source and select **"Salary."** This tells FBR your income type.
   - **Bank account** — add your IBAN if prompted.
   - **Attachments** — attach the supporting documents IRIS requests (typically CNIC copy and a utility bill for address proof).
4. **Submit** the form.
5. After a short processing delay, check the **Completed Tasks** folder. You should see **"181 (Order to grant registration)."** Registration is now granted.

> If the user is also (separately, in future) registering a business/sole-proprietorship, Form 181 is also where a **business name, business address, and principal activity** would be added, and a separate **STRN** (sales tax) path exists. That's out of scope for a pure salaried filer — flag it only if the user mentions business income.

---

## Voluntary registration vs. a 114(4) notice <a name="voluntary-vs-notice"></a>

Two ways a registration/return task can originate, and the user should know which they're in:

- **Voluntary** — the user initiates registration and filing themselves. The forms are labelled "filed voluntarily" (Form 181 for registration, Form 114(1) for the return). **This is the normal path for someone choosing to become a filer.**
- **114(4) — "Notice to file return."** FBR has issued a **notice** compelling the person to file (e.g., because third-party data shows taxable activity but no return). Same return form, different trigger, and there may be a compliance deadline attached to the notice. If the user mentions they "got a message/notice from FBR to file," they may be responding to a 114(4) notice rather than filing voluntarily — handle the deadline accordingly.

---

## Alternative channel: the Tax Asaan mobile app <a name="tax-asaan"></a>

FBR's free **Tax Asaan** app (Android/iOS) is an alternative to the web portal for both registration and filing. Per FBR, it supports:

1. Wizard-based Income Tax Return filing (Salaried & Normal Return)
2. Income Tax Registration (Signup)
3. Sales Tax Registration
4. Online Verification Services (ATL, Profile Inquiry, etc.)
5. e-Payment
6. Withholding Deduction(s) Data
7. Forgot Password

Its salaried return is a guided, wizard-style flow (roughly eight steps) that some users find friendlier than the web IRIS forms.

**Caveats to tell the user:** In practice the app sometimes lags the web portal — the current tax year's return form can appear on the app later than on the web, and some fields/edge cases are only fully editable on the web portal. Many filers use **both**: the app for quick registration/verification, the web for the actual return and wealth statement. Recommend the **web portal (iris.fbr.gov.pk)** as the primary tool for the return itself, with the app as a convenience for registration, e-payment, and ATL checks.

---

## Maloomat: checking what FBR already knows about you <a name="maloomat"></a>

**Maloomat** (the FBR **Tax Profiling System**, accessible via the FBR site / Tax Asaan) lets a registered user view the **third-party data FBR already holds** about them: bank withholding, vehicle ownership, property transactions, utility data, etc.

Why it matters for filing: FBR cross-checks your declared return against this data. Reviewing Maloomat **before** filing lets the user (a) capture all the withholding they can claim back, and (b) avoid a mismatch between declared income/assets and what FBR independently sees — a common audit trigger. Treat Maloomat as a pre-filing reconciliation source alongside the user's own bank statements and withholding certificates.

---

## Do you ever need to visit an RTO? <a name="rto"></a>

**For a salaried individual: no.** Registration and filing are fully online. The Regional Tax Office (for an Islamabad-based user, **RTO Islamabad**) has jurisdiction over the file, but a physical visit is only relevant for unusual situations — e.g., biometric/identity problems that block online verification, certain manual corrections, or business registrations requiring physical premises verification. The skill should default to the online path and only mention the RTO if the user hits a verification wall they can't clear online.

> Location note: the tax process is **federal and identical nationwide**. Being in Islamabad vs. Karachi vs. anywhere else changes only *which* RTO nominally holds the file, not the IRIS steps, forms, slabs, or deadlines.

---

## Validation: how to know registration succeeded <a name="validation"></a>

Registration is complete when **all** of these are true:

- You can log into iris.fbr.gov.pk with your CNIC + password.
- The **Completed Tasks** folder shows **"181 (Order to grant registration)."**
- Your profile shows a registered status with "Salary" as a source of income.

Once this is confirmed, proceed to **Step 2 — filing the return** (`03-return-filing.md`).
