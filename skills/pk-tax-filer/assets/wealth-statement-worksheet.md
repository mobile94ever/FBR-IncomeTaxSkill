# Wealth Statement Worksheet

Use this to build your net-asset figures and feed the reconciliation. Values at **cost**, as at **30 June** of each year. Then run the `reconcile` command to confirm a zero gap before entering anything in IRIS. (See `references/04-wealth-statement.md`.)

---

## 1. Assets (at cost)

| Asset | Opening (prior 30 Jun) | Closing (this 30 Jun) |
|-------|-----------------------:|----------------------:|
| Property (land/house/plot/shop) | | |
| Vehicle(s) | | |
| Bank balances (all accounts) | | |
| Cash in hand | | |
| Investments (shares/funds/bonds/prize bonds) | | |
| Business capital (if any) | | |
| Foreign assets (if any) | | |
| Receivables / loans given to others | | |
| Household effects / jewellery | | |
| **Total assets (A)** | | |

## 2. Liabilities

| Liability | Opening (prior 30 Jun) | Closing (this 30 Jun) |
|-----------|-----------------------:|----------------------:|
| Bank/personal loans | | |
| Mortgage | | |
| Credit balances / payables | | |
| **Total liabilities (L)** | | |

## 3. Net assets

| | Opening | Closing |
|---|--------:|--------:|
| **Net assets = A − L** | | |

- Opening net assets → use as `--opening`
- Closing net assets → use as `--closing`

---

## 4. The year's flows

| Item | Amount (PKR) | Goes to |
|------|-------------:|---------|
| Total income for the year (taxable salary + any exempt income) | | `--income` |
| Personal expenses (sum from the checklist, section G) | | `--expenses` |
| Inflows — gift received | | `--inflows` |
| Inflows — loan received | | `--inflows` |
| Inflows — inheritance | | `--inflows` |
| Inflows — foreign remittance received | | `--inflows` |
| Inflows — proceeds from selling an asset | | `--inflows` |
| Outflows — gift given | | `--outflows` |
| Outflows — loan given / repaid | | `--outflows` |

> Note: **buying** an asset is NOT an inflow or outflow — it's just cash → asset (net assets unchanged). Only record genuine inflows (money in from outside) and outflows (money out to outside).

---

## 5. Reconcile (the gate IRIS enforces)

```
opening + income + inflows − expenses − outflows  ==  closing
```

Run:
```
python pk_tax.py reconcile \
  --opening  <opening net assets> \
  --income   <total income> \
  --expenses <total expenses> \
  --inflows  <inflow1> <inflow2> ... \
  --outflows <outflow1> <outflow2> ... \
  --closing  <closing net assets>
```

- **Gap = 0** → reconciled; safe to enter in IRIS.
- **Positive gap** → assets grew more than sources explain; you likely **forgot an inflow** (or understated income/expenses).
- **Negative gap** → sources exceed asset growth; you likely **understated closing assets** (or overstated expenses / missed an outflow).

Do **not** force the balance with a fake cash figure — find the real missing item.
