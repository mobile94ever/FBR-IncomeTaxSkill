# 04 — IRIS form selection & handling a notice

> **Step 5 in the workflow.** Output: the *correct* IRIS return form open for the right tax year — one that carries the **Adjustable Tax**, **Fixed/Final Tax**, and the full **§116 Wealth Statement** sections — with any FBR notice properly answered (not ignored). This file is purely about *getting into the right form and clearing the notice*; entering income/§154A tax is `references/05-entering-income-and-final-tax.md`, credits are `references/06-adjustable-tax-credits.md`, and the wealth statement is `references/07-wealth-statement-and-reconciliation.md`.
>
> **Caveat.** This is preparation guidance, not formal tax or legal advice. Task numbers, tab labels, and menu paths drift between IRIS versions and tax years — every "Task" number below is marked **(verify on the live form)**. For a notice with a tight or already-passed deadline, an ambiguous section, or a best-judgment-assessment risk, get a qualified advisor involved *before* you reply — see `references/10-risks-backyears-and-advisor.md`.

## Table of contents
- [114(1) voluntary vs 114(4) on-notice](#voluntary-vs-notice)
- [First: enumerate your IRIS inbox and find the notice](#find-notice)
- [How to open and reply to a 114(4) notice](#reply)
- [The form-enablement reality (which form actually has the sections you need)](#form-reality)
- [How to get the right form enabled](#enable)
- [Map of the form: tabs and left-nav](#map)
- [Quick decision flow](#decision)
- [Common gotchas](#gotchas)

---

## 114(1) voluntary vs 114(4) on-notice <a name="voluntary-vs-notice"></a>

These are two routes to the *same* annual income-tax return. The income heads, the §154A treatment, the credits, and the wealth statement are identical — only the **trigger** and the **menu entry** differ.

| | **114(1) — voluntary** | **114(4) — on a notice** |
|---|---|---|
| Trigger | You choose to file (e.g. to get on the ATL) | FBR issued you a **notice to file the return for a complete year** because you didn't file by the due date / they want the year on record |
| IRIS menu | **Declaration → "Return of Income filed voluntarily" (114(1))** | The notice appears in your **Inbox**; open it and **Reply**, which launches the return form for that year — commonly labelled **"Return of Income filed on notice for complete year"** under **114(4)** |
| Deadline | The annual return due date for the tax year | The **due date stated inside the notice** — this overrides the normal date; **do not miss it** |
| If ignored | Stay a non-filer (no immediate assessment) | FBR can pass an **ex-parte best-judgment assessment** (commonly cited as §121, sometimes §122C on older notices) **+ §182 penalty + §205 default surcharge**. Ignoring a notice is the worst option. |
| Revisable later? | Yes, under §114(6) (60 days voluntarily, or with Commissioner approval) | Yes, same §114(6) route |

**Key point for this case type:** whether you arrive via 114(1) or 114(4), you are filing the *full individual return* — salary head + Business (for §154A export) + Adjustable Tax + Fixed/Final Tax + the §116 Wealth Statement. A notice does **not** put you on a stripped-down form; see the form-enablement section below.

**Receiving a notice is not an accusation.** A 114(4) is FBR saying "we believe you should have filed this year — file it." For a first-time IT-export filer who genuinely owed little/nothing (and is usually in a net-refund position because the local employer over-withheld salary), the substantive answer is simply to **file an accurate return**. The notice closes when the return is accepted.

---

## First: enumerate your IRIS inbox and find the notice <a name="find-notice"></a>

Before replying to anything, **list every open notice** — there may be more than one year, and back-year notices change your strategy (`references/10-risks-backyears-and-advisor.md`).

1. Log in at **iris.fbr.gov.pk** (IRIS 2.0).
2. Open the **Inbox** (the message/notification area on the dashboard). Some versions split this into **Inbox / Outbox / Draft / Completed Tasks / In Process**.
3. **Read every item.** For each notice record:
   - the **Tax Year** it relates to,
   - the **section** it's issued under (e.g. 114(4) to file; 176/177 information or audit; 122 amendment),
   - the **due date** to respond.
4. Build a one-line list — *year → section → due date* — and triage:
   - **114(4) "file the return"** → file the return for that year (this skill).
   - **Audit/information notices (177/176/122)** → higher stakes; loop in an advisor.
5. **Don't reply to the first notice and stop.** Clear *all* open notices, oldest/most-urgent deadline first.

> If you can't see the notice you were told about (e.g. you only got an SMS/email), it should still be in the IRIS Inbox under your login. If it truly isn't there, call the **FBR helpline 051-111-772-772** or your **Regional Tax Office (RTO)** to confirm it exists and is attached to your CNIC/NTN.

---

## How to open and reply to a 114(4) notice <a name="reply"></a>

1. **Inbox → open the 114(4) notice.** Read it in full — note the tax year, the due date, and any specific paragraph asking for particular information.
2. Use the notice's **"Reply"** action. On a "file the return for a complete year" notice, Reply **opens the return form** for that exact tax year (you don't separately go to the Declaration menu — the notice wires you to the right year).
3. **Confirm the tax year shown matches the notice.** The slab rates, the §154A rate/sunset, the surcharge, and the wealth-statement opening/closing dates all key off the year — confirm the current FBR position for *that* tax year (don't assume this year's rules; **verify on the live form / current FBR notification**).
4. **Fill the return** exactly as you would a voluntary one — follow `references/05`, `06`, `07`, `08` in order.
5. **Submit via the Verification tab + PIN** (`references/08-attributes-attachments-submission.md`).
6. **Confirm the notice closes.** After a successful submission, the **notice should leave the open-notice list** and the return (with its embedded §116 wealth statement) should appear in **Completed Tasks**. The wealth statement is *embedded* in the individual return — it is **not** a separate task — so Completed Tasks shows the **return + the now-closed notice**, not three separate items.

> **If the deadline is tight or already passed:** file ASAP regardless — the §182 late-filing reductions lapse quickly, and for a **net-refund** return the most probable §182 exposure is **Rs 0** (no-loss-of-revenue case law). The *certain* cost of being late is the flat **§182A ATL surcharge** (Individual **Rs 1,000** — verify the current amount), handled in `references/09-refund-atl-and-aftermath.md`. If the notice's due date has already lapsed, you may need a **time-extension request** or to simply file and let the return close the notice — confirm the right mechanic with the helpline/advisor.

---

## The form-enablement reality (which form actually has the sections you need) <a name="form-reality"></a>

This is the part that trips people up. **There is more than one individual return form in IRIS, and they don't all expose the same sections.** For an IT-export filer you need a form that carries **(a)** an income place for §154A export, **(b)** the **Fixed/Final Tax** schedule, **(c)** the **Adjustable Tax** schedule, and **(d)** the full **§116 Wealth Statement**.

The three forms you're likely to meet (Task numbers **drift — verify on the live form**):

| Form (Task #, *verify on live form*) | What it is | §154A income place | Fixed/Final Tax schedule | Adjustable Tax | §116 Wealth Statement | Use for this case? |
|---|---|---|---|---|---|---|
| **Task ~2113** *(verify)* | **On-notice** individual return — *"Return of Income filed on notice for complete year"* (114(4)) | **No dedicated 154A line** in the income heads → declare export under **Business → Other Revenues → Others** | **Yes** | **Yes** | **Yes (full)** | **Yes** — this is what a 114(4) notice usually launches, and it *does* carry everything you need despite lacking a native 154A income line |
| **Task ~2176** *(verify)* | Individual **normal return** | **Yes — native §154A section** | Yes | Yes | Yes | **Yes** — preferred if available, because §154A income has a dedicated home |
| **Task ~2179** *(verify)* | **Salary-only** simplified return (114(I)-style) | **No** — built for salary + other-sources only | Limited/absent | Limited | Yes | **No — WRONG** when there is export income; it cannot properly carry the §154A export stream |

**Takeaways:**

- **A missing "154A" income line is *not* a blocker.** On the **Task ~2113** on-notice form, you declare the **full gross export proceeds** under **Business → Other Revenues → "Others"** (in the *Amount Exempt / Subject to Fixed/Final Tax* column), and you compute the 1% / 0.25% in the **Fixed/Final Tax** schedule's §154A line. The income head and the final-tax schedule both carry the *same* gross figure **by design** — that is not double taxation (final-tax-column income is excluded from normal taxable income). Full mechanics in `references/05-entering-income-and-final-tax.md`.
- **Never file the salary-only form (Task ~2179)** when you have export income — it has nowhere to put the §154A stream or its tax, so you'd either under-declare or mis-declare.
- **If you have a choice, the form with a native §154A section (Task ~2176) is cleaner.** But if a 114(4) notice has already launched Task ~2113, that form is *complete enough* — you do **not** need to abandon it; just use Business → Other Revenues.
- **Confirm the form carries all four** of: an income place for export, the Fixed/Final Tax schedule, the Adjustable Tax schedule, and the §116 Wealth Statement, **before** you start entering data — see the [form map](#map) below.

---

## How to get the right form enabled <a name="enable"></a>

If the form that opened doesn't expose a section you need (e.g. you landed on a salary-only form, or the Fixed/Final Tax / Wealth Statement sections aren't appearing):

1. **Check you picked the right Declaration entry / replied to the right notice.** Going in via **Declaration → 114(1)** for a *voluntary* normal individual return, or via the **114(4) notice → Reply**, should give you a form with the full section set. A salary-only form usually comes from choosing the *simplified salaried* declaration — back out and pick the **normal individual return**.
2. **Confirm the tax year** — some sections only render once the correct year is selected.
3. If the correct form still isn't available to you, request enablement through any of:
   - **FBR helpline: 051-111-772-772** (also `helpline@fbr.gov.pk`) — they help taxpayers navigate IRIS and can flag a form-availability issue.
   - **Your Regional Tax Office (RTO) / the assessing officer** named on the notice — they can enable the correct task against your profile.
   - **A tax advisor / e-intermediary**, who files these routinely and can get the right form opened quickly.
4. **Don't force-fit the wrong form.** If only a salary-only form is available and you have export income, get the proper form enabled rather than mis-declaring — mis-classified export income is exactly the kind of thing that turns into an audit query (`references/10`).

---

## Map of the form: tabs and left-nav <a name="map"></a>

Use this to orient yourself once the form is open. **Field labels are stable; internal numeric codes are not asserted here — navigate by label and verify on the live screen.** The consolidated label/code map is `references/11-iris-field-and-code-reference.md`.

### Top tabs (the form's stages)

- **Data** — all income heads, computations, credits, and the wealth statement live under here (see left-nav below). This is where you spend almost all your time.
- **Amortization** — intangibles amortisation; usually **empty** for a §154A solo exporter.
- **Depreciation** — business asset depreciation; usually **empty** here (no normal-tax business profit).
- **Minimum Tax** — minimum-tax schedule; usually not engaged for a final-tax export filer.
- **Option out of PTR** — **leave BLANK** to *stay* in the §154A **final** regime. Opting out of the presumptive/final regime is an affirmative action you do **not** want here (see `references/05`).
- **Payment** — for attaching a PSID/CPR if any net tax is payable. In a net-refund case this is typically untouched.
- **Attachment** — *not* a general upload area; it exposes only specific categories (business financial statements; capital-asset / 7E / exemption evidence). A §154A filer with no normal-tax business profit usually attaches **nothing** here — see `references/08`.
- **Attribute** — Business Sector, Residence Status, number of children, etc. Set **Business Sector-1 = "Exporter – Information Technology"** and **Residence = Resident** (details in `references/08`).
- **Verification** — enter your **PIN** to submit. This is the final step.

### Left-nav under **Data** (the section tree)

- **Employment**
  - **Salary** — local-employer salary goes here (normal-tax column). See `references/05`.
- **Property** — rental income (usually nil here).
- **Business**
  - **Manufacturing / Trading** (usually nil)
  - **Other Revenues** — **this is where §154A export gross proceeds are declared** (line *"Others"*, in the *Amount Exempt / Subject to Fixed/Final Tax* column). ← key for this case
  - **Expenses**
  - **Adjustments**
  - **Business Assets**
  - **7F** (sector-specific; usually n/a)
- **Capital Gain** — (usually nil)
- **Other Sources** — bank profit, etc. (only if you have it)
- **Foreign Sources / Agriculture** — **usually nil** here: foreign-*client* income for work done **in Pakistan** is **Pakistan-source business income** (§101), *not* foreign-source — which is also why a **§116A Foreign Income & Assets Statement is generally not triggered**. See `references/02-income-classification-154a.md`.
- **Tax Chargeable / Payments**
  - **Deductible Allowances**
  - **Tax Chargeable**
  - **Tax Reductions**
  - **Tax Credits**
  - **Capital Assets**
  - **Adjustable Tax** — claim withholding credits here (s149 salary, s236Y, phone, internet, s234 vehicle). See `references/06-adjustable-tax-credits.md`.
  - **Fixed / Final Tax** — **the §154A export tax line lives here** (1% / 0.25%). See `references/05`.
  - **Minimum Tax**
  - **Average Tax**
  - **Computations** — the net result (refund/payable). Click **Calculate** to recompute.
- **116 – Wealth Statement**
  - **Personal Expenses**
  - **Personal Assets / Liabilities**
  - **Reconciliation of Net Assets** — must net to **zero** or IRIS blocks submission. See `references/07-wealth-statement-and-reconciliation.md`.

> If your form is missing **Business → Other Revenues**, the **Fixed/Final Tax** schedule, the **Adjustable Tax** schedule, or the **116 Wealth Statement** group, you are probably on the **wrong form** (likely the salary-only Task ~2179) — go back to [How to get the right form enabled](#enable).

---

## Quick decision flow <a name="decision"></a>

1. **Do you have an FBR notice in your Inbox?**
   - **Yes** → enumerate *all* notices first ([find-notice](#find-notice)). For each 114(4) "file the return" notice → **open → Reply → fill → submit** ([reply](#reply)). For audit/information notices → advisor (`references/10`).
   - **No** → file voluntarily: **Declaration → "Return of Income filed voluntarily" (114(1))** → select the tax year.
2. **Did the right form open?** Confirm it has: a place for export income (Business → Other Revenues *or* a native §154A section), the **Fixed/Final Tax** schedule, the **Adjustable Tax** schedule, and the **§116 Wealth Statement** ([map](#map)).
   - **No / salary-only form** → [get the right form enabled](#enable).
3. **Confirm the tax year** matches the notice / your intent, and confirm the **current FBR rules for that year** (slabs, §154A rate + PSEB-rate sunset, surcharge) — *verify on the live form / current notification*.
4. Proceed to `references/05` (income + §154A tax).

---

## Common gotchas <a name="gotchas"></a>

- **Treating the 114(4) notice as optional.** It is not — ignoring it can trigger a best-judgment assessment + penalty + surcharge. File the return; that closes the notice.
- **Replying to one notice and missing another year.** Enumerate the *entire* Inbox first.
- **Landing on the salary-only form and forcing the export income in anyway.** Get the proper form enabled instead.
- **Panicking that the on-notice form "has no 154A line."** It doesn't need one — use **Business → Other Revenues** + the **Fixed/Final Tax** schedule (`references/05`).
- **Opting out of PTR by mistake.** Leave the **Option out of PTR** tab blank to keep §154A as *final* tax.
- **Assuming Task numbers / tab labels are fixed.** They drift across IRIS versions and tax years — **verify on the live form**, and confirm the year-specific FBR position before relying on any rate, slab, deadline, or the PSEB-rate sunset.
- **Expecting the wealth statement as a separate "task."** It's embedded in the individual return; Completed Tasks shows the return + the closed notice.

---

**Sources (current FBR/IRIS procedure, verify for your tax year):**
- [FBR — File Income Tax Return](https://fbr.gov.pk/categ/file-income-tax-return/51147/80860/%2071160)
- [IRIS 2.0 portal](https://iris.fbr.gov.pk/)
- [FBR Helpline (051-111-772-772)](https://www.fbr.gov.pk/fbrs-helpline-facilitating-taxpayers-/132149)
- [FBR KnowledgeBase](https://help.fbr.gov.pk/)
