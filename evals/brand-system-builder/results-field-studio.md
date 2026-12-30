# Field Studio — validation record (2026-12-30)

Input: synthetic Field Studio source revision demo-1 and Brand System Builder at 7faf657. A supervised worked example, not an independent model evaluation. No real client files.

| Check | Result | Evidence |
|---|---|---|
| Source-derived settings implementation | PASS (static source only) | python3 scripts/check_field_studio.py |
| Canonical source mapping and historical receipt status | PASS | Source manifest and receipts checked |
| Product accent, radius scope, field label negative controls | All three rejected | check_field_studio.py mutation controls |
| Desktop/mobile rendering, keyboard interaction, subjective brand fidelity | NOT RUN | Open review.html and inspect settings at 375px and 1280px; check keyboard focus manually. |
| Independent fresh-agent transfer, baseline comparison, public date-precedence prompt | NOT RUN | Cases 6, 10, 11, 12; use only supplied source in separate workspace, record exact model/version, no answers or held-out output in context. |

The checker asserts CSS and markup patterns, contrast math and file/receipt references. It does not substitute for a browser accessibility audit, actual mobile measurements or a fresh agent. The settings example is authored under supervision, not a held-out evaluation. No deployed service or paid generation.
