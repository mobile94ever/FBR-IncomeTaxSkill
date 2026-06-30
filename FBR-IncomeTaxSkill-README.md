# FBR Income-Tax Skills (Pakistan)

Two reusable **Agent Skills** that turn filing a Pakistani income-tax return on **FBR IRIS** into a guided, field-level workflow — with stage-by-stage reference docs, fillable worksheets, ready email templates, and a dependency-free tax calculator.

> ⚠️ **Not tax or legal advice.** These are *preparation aids*, not a substitute for a qualified tax advisor. Pakistan's tax rules — slabs, rates, withholding sections, fees, and deadlines — change with every Finance Act. The skills are written to tell you *"verify the current FBR notification,"* but **you must confirm the live position for your tax year**, and get professional sign-off for anything ambiguous, on-notice, or high-value.

---

## What's inside

```
skills/
├── pk-tax-filer/         # generic salaried filer (the safe default)
└── pk-it-export-filer/   # §154A IT/software exporter (often + salary)
```

### 1. `pk-tax-filer` — the generic salaried filer
For a **resident salaried individual** becoming a filer: register an NTN on IRIS → file the annual return (**Form 114(1)**) with the mandatory **Wealth Statement (Section 116)** → pay any tax via PSID → land on the **Active Taxpayer List (ATL)**. It defaults to the **safe, well-supported salaried treatment** (including the common foreign-employer-paid-in-PKR salary case) and flags where professional advice is warranted.

Covers: the *filer vs NTN vs ATL* distinction · registration (Form 181) · salaried slabs & the high-earner surcharge · the §149 employer-withholding credit and the **duplicate-prefill trap** · adjustable credits · the Wealth Statement & zero-gap reconciliation · **§170 refunds** & Primary-IBAN setup · ATL, the **§182A** late-filer surcharge, and the separate **§182** late-filing penalty · deadlines · common mistakes · and an IRIS field map.

### 2. `pk-it-export-filer` — the §154A IT / software exporter
For a resident individual with **foreign-client IT / IT-enabled / software EXPORT income taxed under Section 154A** (1% non-PSEB / 0.25% PSEB **final tax**) — frequently **combined with local salary** on one return — filed on IRIS **including on a 114(4) notice**, with the wealth statement, a refund, and the ATL.

Covers: the high-stakes **§154A vs salary classification** call · PSEB 0.25% vs 1% · the **exact IRIS entry** (Business → Other Revenues + the **Fixed/Final Tax** schedule, the two-place mechanism) · adjustable credits (incl. the duplicate-withholding gotcha and removing credits that aren't yours) · the **zero-gap** Wealth-Statement reconciliation and the soft *gifts/family-support* handling · attributes, attachments & submission · refund / ATL / aftermath · audit-defence file, **back-year/notice strategy**, PRCs, and PSEB · plus a full field/code map.

### Which skill do I use?
| You are… | Use |
|---|---|
| A genuine **employee** (incl. of a foreign company, working from Pakistan) | **`pk-tax-filer`** |
| An **independent** IT / software / IT-enabled **service-exporter** (services/consulting contract, invoices, own costs) | **`pk-it-export-filer`** |
| Both (salary **and** independent export in the same year) | **`pk-it-export-filer`** (handles both streams on one return) |

`pk-tax-filer` cleanly **hands off** to `pk-it-export-filer` once a genuine independent-export situation is established — it never nudges a real employee off the safe salaried default.

---

## Each skill is self-contained
- **`SKILL.md`** — the entry point: who it's for, the end-to-end workflow, the critical decisions, and cross-cutting principles.
- **`references/`** — detailed, sourced reference files (one per stage of the filing).
- **`assets/`** — fillable checklists, worksheets, and email / advisor-handoff templates.
- **`scripts/*.py`** — a **dependency-free Python 3** calculator: salaried slab tax, the §154A export tax, and a wealth-statement reconciliation check.

---

## Install & use (Claude Code / compatible agents)

These are [Claude Code](https://claude.com/claude-code) Agent Skills. Drop a skill folder into your skills directory:

```bash
git clone https://github.com/mobile94ever/FBR-IncomeTaxSkill.git

# User-level (available in every project):
cp -r FBR-IncomeTaxSkill/skills/pk-tax-filer       ~/.claude/skills/
cp -r FBR-IncomeTaxSkill/skills/pk-it-export-filer  ~/.claude/skills/

# …or project-level: copy into  <your-project>/.claude/skills/
```

Then in Claude Code either **invoke directly** — `/pk-tax-filer` or `/pk-it-export-filer` — or just **describe your situation**; the skills auto-trigger on relevant terms (e.g. *FBR, IRIS, NTN, 154A, IT export, freelancer tax, wealth statement, ATL, filer, 114(4)*).

> No agent? The `SKILL.md` and `references/` files are plain Markdown — readable as a standalone filing guide.

### Run the calculator standalone
```bash
# §154A exporter (+ salary): salary slabs + 1%/0.25% export + net refund
python skills/pk-it-export-filer/scripts/pk_export_tax.py calc \
    --year 2025 --salary 2000000 --export 2400000 --pseb

# generic salaried slab tax
python skills/pk-tax-filer/scripts/pk_tax.py calc --year 2026 --income 12000000

# wealth-statement reconciliation (gap must be 0)
python skills/pk-it-export-filer/scripts/pk_export_tax.py reconcile --help
```
Requires Python 3 — no dependencies.

---

## Scope & caveats
- **Generic & reusable** — contain **no personal data**; only placeholders (`XXXXX-XXXXXXX-X`, `PKXXBANK…`, `[your bank]`) and illustrative round-number examples.
- **Pakistan-specific**, resident individuals.
- **Currency matters** — tax facts are date-sensitive (slabs, the §182A surcharge, the PSEB 0.25% sunset, deadlines). The skills say *"verify the current FBR position"* throughout; always confirm for your tax year before relying on a figure.
- **Not affiliated with FBR** or with Anthropic. Provided as-is, without warranty.

## Contributing
Issues and PRs welcome — especially **currency updates** when a new Finance Act changes slabs, rates, fees, or IRIS form behaviour.

## License
No license is set yet. If you want others to reuse and adapt this freely, consider adding an open-source license (e.g. **MIT**) by creating a `LICENSE` file. Until then, all rights are reserved by default.
