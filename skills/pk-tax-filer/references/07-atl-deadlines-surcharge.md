# 07 — ATL, Deadlines, Late-Filer Surcharge, and Verification

> This is **Step 3** — the result that makes the user a "filer." This file covers how to land on the ATL, the deadline that decides active-vs-late, the Section 182A surcharge that late filers must pay, and how to verify status.

## Table of contents
- [The filing deadline](#deadline)
- [On-time vs. late: what determines your status](#status)
- [The Section 182A ATL surcharge](#182a)
- [How to pay the ATL surcharge](#pay-surcharge)
- [How and when your name appears on the ATL](#appears)
- [Verifying ATL status (three methods)](#verify)
- [Staying a filer year after year](#staying)

---

## The filing deadline <a name="deadline"></a>

- The annual due date for **individuals** is **30 September** following the end of the tax year (the tax year ends 30 June).
- **FBR frequently extends** this under Section 214A. For **Tax Year 2025**, the date was extended (first to 15 October, then) to **31 October 2025**.
- The skill should **not** hard-code a fixed date — check FBR's current notification for the year in question, because extensions are announced close to the deadline almost every year.

> For a first-time filer acting in mid-2026 for TY2025, the deadline has already passed → **late filer** path (pay the surcharge to get listed). For TY2026, aim to file by the (extended) due date to stay an **active filer**.

---

## On-time vs. late: what determines your status <a name="status"></a>

| Filed... | Status | Consequence |
|----------|--------|-------------|
| **On or before** the due date (or FBR-extended date) | **Active filer** | Listed on ATL normally, **free**. Best position. |
| **After** the due date | **Late filer** | Must **pay the Section 182A surcharge** to be added to the ATL; also flagged "late filer," which carries **higher withholding than an active filer** on certain transactions (currently most relevant to immovable-property advance tax under 236C/236K). |
| **Not at all** | **Non-filer** | Not on ATL; Tenth Schedule penalty rates (≈ +100% withholding). |

The takeaway for the user: **on-time filing is materially better** than filing late and paying to get listed — both put you on the ATL, but only on-time filing avoids the late-filer flag and surcharge.

---

## The Section 182A ATL surcharge <a name="182a"></a>

If you file **after** the due date and want your name on the ATL, Section 182A requires a **surcharge for ATL inclusion** — a **flat fee that varies by taxpayer category** and that has been **date-keyed**: the amount that applies depends on **WHEN you pay**.

| Taxpayer type | Through **30 June 2026** | From **1 July 2026** (Finance Act 2026) |
|---------------|-------------------------:|----------------------------------------:|
| **Individual** | **Rs 1,000** | **Rs 25,000** |
| Association of Persons (AOP) | Rs 10,000 | Rs 50,000 |
| Company | Rs 20,000 | Rs 100,000 |

The Finance Act 2026 (effective **1 July 2026**) raised the §182A surcharge from the older Individual Rs 1,000 / AOP Rs 10,000 / Company Rs 20,000 schedule to Individual Rs 25,000 / AOP Rs 50,000 / Company Rs 100,000. Just as you **must not hard-code the deadline** (verify the current FBR notification), you must **not present a single static surcharge number** — **always verify the current figure on the live IRIS e-Payment screen / current FBR notification before paying**, because the amount that applies depends on when payment is made.

FBR is explicit: **only after payment of the surcharge does the late filer's name become part of the ATL**. Activation typically follows within a few hours (commonly cited 3–5 hours) and is reflected on the next weekly update.

---

## Two different late-filing charges — don't confuse them <a name="two-charges"></a>

A late filer is typically exposed to **BOTH** of the following — they are **separate** charges under **separate** sections:

- **§182A ATL-restoration surcharge** — the **flat ATL-inclusion fee** above (Individual Rs 1,000 / AOP Rs 10,000 / Company Rs 20,000 through 30 June 2026; Individual Rs 25,000 / AOP Rs 50,000 / Company Rs 100,000 from 1 July 2026 — verify before paying). It is purely the *add-to-list* fee and is **flat by category**, not tied to your tax.
- **§182(1) late-filing PENALTY** — a **separate penalty for filing the return late**, computed at **0.1% of the tax payable per day of default**, **capped at 50% of the tax payable**, with a **minimum of Rs 40,000** — reduced to a **minimum of Rs 5,000** only where **75%+ of income is salary AND salary income is below Rs 5,000,000**. It is **generally levied via a §182(2) notice** (i.e., raised by the department rather than self-paid at filing).

Because the §182(1) penalty keys off **NET tax payable**, on a **net-refund return** the §182 penalty is often **nil** — but **do not assume; verify for your year**. The §182A flat surcharge, by contrast, is owed regardless because it is the price of getting back onto the ATL.

---

## How to pay the ATL surcharge <a name="pay-surcharge"></a>

The surcharge is paid like any other tax — by generating a **PSID** and paying it (full mechanics in `08-payments-psid-cpr.md`). Key specifics for this payment:

1. In IRIS **e-Payments**, create a payment under the **Income Tax** payment type.
2. Choose the **payment nature "Misc"** (miscellaneous) head, and label it the **Surcharge for ATL** (Section 182A). *(Confirm the exact head label in the live e-Payment screen; "Misc / Surcharge u/s 182A" is the commonly used selection.)*
3. Enter the amount **that the live screen / current FBR notification shows for your category and payment date** — for an individual, **Rs 1,000 through 30 June 2026 but Rs 25,000 from 1 July 2026** (Finance Act 2026). Do **not** rely on a remembered figure; confirm it before paying.
4. Generate the **PSID** and pay it (online banking / ATM / mobile wallet / over the counter).
5. The **CPR** is generated on payment. Within a few hours your ATL status should flip to active (as a late filer) on the next update.

> You must have **already filed the return** for the relevant year before the surcharge will put you on the ATL — the surcharge is the *add-to-list* fee for a late but **filed** return, not a substitute for filing.

---

## How and when your name appears on the ATL <a name="appears"></a>

- **On-time filer heading into the annual list:** appears when the **annual ATL is published on 1 March** (built from the prior tax year's returns) and on the **weekly Monday** updates thereafter.
- **Late filer:** appears on the **next weekly (Monday) update** after the return is filed **and** the Section 182A surcharge is paid — often within hours of payment, reflected at the next refresh.

Recall the ATL lifecycle from `01-filer-concepts.md`: published **1 March**, valid to **end of February** next year, refreshed **every Monday**.

---

## Verifying ATL status (three methods) <a name="verify"></a>

1. **SMS (fastest):** Type **`ATL`(space)`13-digit CNIC`** and send to **9966**. You'll get a reply stating whether the CNIC is active on the ATL. *(For an AOP/company, send the 7-digit NTN instead.)*
2. **FBR Online Verification Portal:** On the FBR website, open **Online Verification → Active Taxpayer List (Income Tax)**, enter the CNIC/NTN and the date, and check status. The full ATL can also be **downloaded** from the FBR site.
3. **IRIS dashboard / Tax Asaan app:** Your filer status is reflected in your IRIS profile and via the app's verification services.

Confirm active status after filing (and after paying the 182A surcharge if late) before relying on filer rates for any bank/vehicle/property transaction.

---

## Staying a filer year after year <a name="staying"></a>

ATL status is **not permanent** — it's tied to **each year's return**:

- File **every** tax year's return (by 30 September / the extended date) to **remain an active filer** continuously.
- Miss a year and you **drop off** the ATL until you file that year (and pay the 182A surcharge as a late filer).
- Set an annual reminder around **August–September** to prepare and file before the deadline. For this user — with **unwithheld foreign salary** — also set aside the **tax cash** during the year, since the whole slab tax comes due at filing (`06-tax-rates-slabs.md`).
