---
name: risk-identification
description: "Flags each gap or unfavorable term in a contract, quoting the exact clause text and page. Use after risk-assessment. A finding without a verbatim quote is invalid."
---

# Risk identification

## When to use
After risk-assessment. Turns every `deviates` or `missing` row into findings.

## Rules (hard)
- Every finding has: category, **verbatim quote**, page, and why it is a risk.
- No quote, no finding. A quote is ONE contiguous passage copied exactly from the contract,
  at most 40 words. No ellipses, no "[...]", never join two separate passages, never paraphrase.
- Choose the quote that best shows the problem *for that category*. A payment risk must quote the
  payment wording, not the indemnity clause next to it.
- For a `missing` clause, set `evidence_type: "absence"` and quote the nearest anchor sentence
  (for example the confidentiality, scope or governing-law sentence) with its page.
- Use only the 8 category ids from the risk framework.

## Be exhaustive
Examine all 8 categories yourself, even when the assessment says `meets`: the assessment can be wrong.
One finding per distinct issue; a category can have several findings. Look for: one-sided terms against our side, unlimited or unclear amounts,
penalties and interest, unilateral rights, automatic renewals, internal contradictions (for example two
different notice periods or dates), wrong or placeholder party names, and protections that are missing.
Terms that favour our side are not risks.

## Output
Findings list (id, category, evidence_type, quote, page, why_risk) for risk-scoring.
