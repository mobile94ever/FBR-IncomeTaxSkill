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

If you file **after** the due date and want your name on the ATL, Section 182A requires a **surcharge for ATL inclusion**:

| Taxpayer type | ATL surcharge (PKR) |
|---------------|--------------------:|
| **Individual** | **1,000** |
| Association of Persons (AOP) | 10,000 |
| Company | 20,000 |

FBR is explicit: **only after payment of the surcharge does the late filer's name become part of the ATL**. Activation typically follows within a few hours (commonly cited 3–5 hours) and is reflected on the next weekly update.

---

## How to pay the ATL surcharge <a name="pay-surcharge"></a>

The surcharge is paid like any other tax — by generating a **PSID** and paying it (full mechanics in `08-payments-psid-cpr.md`). Key specifics for this payment:

1. In IRIS **e-Payments**, create a payment under the **Income Tax** payment type.
2. Choose the **payment nature "Misc"** (miscellaneous) head, and label it the **Surcharge for ATL** (Section 182A). *(Confirm the exact head label in the live e-Payment screen; "Misc / Surcharge u/s 182A" is the commonly used selection.)*
3. Enter the amount: **Rs. 1,000** for an individual.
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
