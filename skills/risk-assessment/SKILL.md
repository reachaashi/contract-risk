---
name: risk-assessment
description: "Applies the single risk framework to a contract: which of the 8 categories to check and what good looks like for our side. Use before risk-identification to produce the per-contract assessment checklist."
---

# Risk assessment

## When to use
After clause extraction. Produces the checklist that risk-identification works from.

## Steps
1. Read `references/framework.md`. It is the single source of truth for categories, "good", red flags and the
   specific tests per category.
2. For each of the 8 categories, run **every** specific test against the whole contract text, not only the
   extracted clauses (headings can be wrong; classify by what the text says).
3. Status: `meets` only if the category passes ALL tests; `deviates` if any test fails; `missing` if the
   contract has no provision at all.
4. List every failed test as a separate issue with the clause reference and a one-line note. One category can
   have several issues.
5. Apply the perspective in the profile (`buyer` or `supplier`). Terms good for a buyer can be risks for a
   supplier.

## Output
One row per category: `category`, `status`, `issues` (list of `{clause_ref, note}`).
