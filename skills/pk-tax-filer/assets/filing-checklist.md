# Filing Checklist — Pakistan Salaried Filer

Fill this in as you collect each item. `[ ]` = to do, `[x]` = done.
(Companion to `references/09-checklist-mistakes.md`.)

## A. Identity & access
- [ ] CNIC number: ____________________
- [ ] Mobile SIM registered in **my own name** (verify: SMS CNIC to **668**)
- [ ] Personal email (only I have access): ____________________
- [ ] IRIS account created and login works (CNIC + password)
- [ ] Registration granted — "181 (Order to grant registration)" in Completed Tasks

## B. Which year am I filing?
- [ ] Tax year: ____________  (named for the 30 June it ends on; TY2025 = Jul 2024–Jun 2025)
- [ ] Checked FBR for the current/extended **deadline** for this year
- [ ] Status I expect: ☐ active filer (on time)  ☐ late filer (pay current §182A surcharge: Rs 1,000 through 30 Jun 2026; Rs 25,000 from 1 Jul 2026 — verify; see references/07)

## C. Income evidence
- [ ] Bank statements for **every** account, full year (1 Jul – 30 Jun)
- [ ] Total PKR salary credited for the year: PKR ____________________
- [ ] Salary certificate / employer letter (if a domestic employer)
- [ ] IBAN(s): ____________________
- [ ] FX encashment/credit certificates (if any money arrived in foreign currency)

## D. Classification (foreign-employer salary) — see references/05
- [ ] My relationship is: ☐ Employment (payslip/benefits/staff) → **file as salary, normal slabs**
                          ☐ Independent service-export (I invoice, own costs) → consider 154A + **consult advisor**
- [ ] If unsure → booked/printed advice to consult a tax advisor before filing

## E. Withholding-tax certificates (adjustable credits)
- [ ] Bank profit/savings WHT certificate — amount: PKR __________
- [ ] Mobile/internet/PTCL advance tax — amount: PKR __________
- [ ] Vehicle token/registration advance tax — amount: PKR __________
- [ ] Electricity WHT (commercial/industrial only) — amount: PKR __________
- [ ] FBR **Maloomat** printout pulled and cross-checked

## F. Wealth statement — assets at COST, as at 30 June (see references/04)
- [ ] Opening net assets reconstructed (prior 30 June) — first-time filers: PKR __________
- [ ] Property (at cost): PKR __________
- [ ] Vehicle(s) (at cost): PKR __________
- [ ] Bank balances (closing, all accounts): PKR __________
- [ ] Cash in hand (realistic): PKR __________
- [ ] Investments (shares/funds/prize bonds/foreign): PKR __________
- [ ] Household effects / jewellery (reasonable, at cost): PKR __________
- [ ] **Liabilities** (loans/mortgage/credit outstanding): PKR __________

## G. Personal expenses (for the year)
- [ ] Rent / property running: PKR __________
- [ ] Utilities (electricity/gas/water/phone/internet): PKR __________
- [ ] Vehicle running / fuel: PKR __________
- [ ] Travel: PKR __________
- [ ] Education: PKR __________
- [ ] Medical: PKR __________
- [ ] Household / general living: PKR __________
- [ ] Functions / donations / gifts given: PKR __________
- [ ] Taxes / loan interest paid: PKR __________

## H. Inflows / outflows to remember (reconciliation)
- [ ] Inflows: gifts received __________, loans received __________, inheritance __________,
      foreign remittances received __________, asset-sale proceeds __________
- [ ] Outflows: gifts given __________, loans given/repaid __________

## I. Foreign-asset trigger (if applicable) — see references/05
- [ ] Do I hold foreign bank accounts / foreign assets? ☐ No  ☐ Yes
- [ ] If Yes and foreign income ≥ US$10,000 **or** foreign assets ≥ US$100,000 →
      **file Section 116A Foreign Income & Assets Statement** in addition

## J. Compute & validate (use the script)
- [ ] Ran `python pk_tax.py calc --year <YY> --income <salary> --withholding <wht>`
- [ ] Tax payable noted: PKR __________
- [ ] Ran `python pk_tax.py reconcile ...` → **gap = 0** (reconciled)

## K. File & verify
- [ ] Salary, WHT credits, wealth statement entered in IRIS; reconciliation balances
- [ ] PSID generated and tax **paid**; CPR reflected
- [ ] Return **submitted** (PIN); both 114(1) + 116 in **Completed Tasks**
- [ ] If late: current §182A surcharge (Rs 1,000 through 30 Jun 2026; Rs 25,000 from 1 Jul 2026 — verify; see references/07) PSID **paid**
- [ ] **ATL verified** — SMS `ATL <CNIC>` to **9966** → active
- [ ] If a refund/credit balance is due: **Primary bank account + matching IBAN in my own name** set in IRIS profile, then **§170 refund application filed** (Refund → "170 (Application for refund of tax paid in excess)" → select Tax Year → submit) — within 2 years; a late filer is not entitled until on the ATL
- [ ] If my income is genuinely **independent IT / software / IT-enabled service EXPORT** (not employment) → use the dedicated **`pk-it-export-filer`** skill (built for §154A final-tax filing); this checklist stays the default for genuine salaried employment

Once K is all `[x]`, you are a **filer**.
