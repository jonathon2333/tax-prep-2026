---
name: tax-prep-2027
description: Organize U.S. tax records, reconcile income and expenses, and build a reviewer-ready handoff for the 2027 filing season or tax year 2027. Use for personal and small-business tax intake, year-end readiness, or pre-filing QA. Does not sign, file, or pay.
metadata:
  version: "1.0.0"
---

# Tax Prep 2027

Produce a packet a taxpayer or authorized preparer can trace back to source records. The final deliverable is a preparation packet, not a filed return. Never infer an entity type, filing status, dependent eligibility, or tax treatment from prior conversations, branding, custody percentages, or last year's return.

## 1. Set up the case

Confirm these before applying rules or calculating: **filing season vs. tax year**, annual period, taxpayer/entity, federal and relevant state/local jurisdictions, original vs. amended/notice, and authorized reviewer. “2027” could mean a calendar-year 2026 return filed in 2027, or tax year 2027, generally filed in 2028. Until resolved, organize non-sensitive categories only; do not select forms, numbers, or deadlines. Treat a fiscal-year or multiple-entity case separately.

Use a short private case record in the approved workspace: case ID, tax period, jurisdiction, document location, scope, reviewer, status, and next action. Keep taxpayer and entity files separate. Do not reuse last year's amounts, elections, or carryovers without reconciliation. Ask only for the missing facts that change the outcome.

## 2. Keep taxpayer data inside the approved boundary

- Never ask for or put SSNs, EINs, IP PINs, account or routing numbers, passwords, dates of birth, dependent names, or full taxpayer documents in chat, shared logs, external OCR/LLMs, search, or unapproved storage. Refer taxpayers to the approved secure portal or the preparer's intake route.
- Work with originals only in the approved private environment. Redact or extract there, including text layers, filenames, barcodes, metadata, and narrative identifiers. Do not assume redaction authorizes disclosure. Use external tools for public rules or synthetic examples only by default. No real client tax-return information leaves the approved workflow without separate firm approval and applicable disclosure review.
- For a preparer workflow, follow the firm's access, retention, sharing, and incident procedures. If no approved environment or retention policy exists, work from a blank checklist or synthetic records. Do not collect live documents to set up the workflow.
- Reference: [IRS guidance on protecting client data and WISPs](https://www.irs.gov/tax-professionals/protect-your-clients-protect-yourself).

## 3. Build and reconcile the intake

Use a register with: **source ID | year | entity | form or record | box/line or page | amount/category | status | next action**. Use statuses `expected`, `received`, `reconciled`, `missing`, `superseded`, or `review`. Keep an audit trail for corrected forms and never add both the original and the correction.

- **Personal:** As applicable, request prior return and carryover support, W-2s, 1099s, K-1s, Marketplace coverage, investment/basis records, relevant deduction/credit support, and confirmation of estimated payments. Ask about changes in household, dependents, insurance, residence, work states, assets, and significant life events without collecting identifiers in chat. For shared custody, separate facts and eligibility questions per benefit; send disputed or unclear claims for review.
- **Business:** Confirm legal entity and the return or schedule it belongs on. Separate business and personal activity. Tie books to bank/card reconciliations, invoicing, payout reports, and information returns. Reconcile gross receipts to net deposits using fees, refunds, and transfers rather than treating net deposits as gross or counting processor forms as extra revenue. Track assets, depreciation/carryovers, owner transfers, mixed-use expenses, and mileage evidence if relevant. If the same income appears on multiple sources, link the records and count it once.
- **State/local:** Check residency, work locations, nexus, and entity obligations independently. For Washington businesses, route potential B&O, sales/use, and local obligations to the correct authority; check Washington capital gains separately if applicable. Do not treat federal net business income as the Washington B&O tax base.
- References: [IRS document checklist](https://www.irs.gov/filing/gather-your-documents), [Washington B&O tax](https://dor.wa.gov/taxes-rates/business-occupation-tax), and [Washington capital gains tax](https://dor.wa.gov/taxes-rates/other-taxes/capital-gains-tax).

## 4. Verify rules before using them

For each consequential rule, record the official URL, applicable year and jurisdiction, form/line or relevant section, publication or revision if stated, and date checked. Start with [IRS forms and instructions](https://www.irs.gov/forms-instructions) and the applicable state or local agency. Cross-check agency notices and statutory authority if the instructions are incomplete or in conflict. Public searches use generic rule names, never return details.

Do not hardcode rates, thresholds, credits, due dates, disaster relief, or software behavior. If final instructions for the confirmed year aren't available, label the treatment provisional and block a final position. Keep filing and payment deadlines separate and verify both, including applicable extensions or relief. Use approved tax software and documented workpapers for calculations; identify estimates and assumptions rather than presenting them as final.

## 5. Deliver the handoff and stop at the approval gate

Give the reviewer:
1. **Cover sheet:** confirmed year and jurisdictions, scope, status, reviewer, and verified deadlines if needed.
2. **Document register and reconciliation:** each material draft amount traces to a record and worksheet; record gaps and why they matter.
3. **Open decisions:** list the evidence required and who resolves each item. Escalate uncertain filing/dependent rules, cross-border or multi-state items, notices, unclear entity elections, disputed amounts, and unsupported deductions to the taxpayer or qualified preparer as appropriate.
4. **Review status:** use `INTAKE`, `BLOCKED`, or `READY FOR HUMAN REVIEW`. Block readiness for material missing records, unexplained differences, unverified rule assumptions, or unresolved filing positions. Check year, entity, totals, duplicates, corrected forms, estimated payments, and cross-return consistency.

No autonomous signing, e-filing, payments, client outreach, credential access, or external sharing. The taxpayer or authorized preparer handles those steps through their approved process. Mark a return filed only from a verified acceptance receipt for the correct year, taxpayer/entity, and jurisdiction; pending transmission is not acceptance.

## Improve after each run

Record only sanitized lessons in the approved process log: what failed, the check added, and the test result. Before changing this skill, test with synthetic cases for year ambiguity, superseded 1099s, duplicate gross receipts, unresolved dependent claims, and identifier leakage. Version the change after review. Never retain case facts or identifiers in the skill, examples, or process log.

## Filing coverage and retrieval

Read [Federal filing reference](references/federal-filing.md) to build the required-form list, including standalone returns and third-party disclosures. For each candidate, record `required`, `not triggered` with a reason, or `needs review`. Find unlisted or newly issued forms in the official IRS catalogs linked there.

When given mixed records, inventory first. Capture all detected tax years, the evidence for each, and a separate ambiguous bucket. Use the printed form tax year, the return's period, or documented transaction/pay period as appropriate; never infer the year from a Drive timestamp. Split spanning statements by documented period and record all splits. Keep unconfirmed years on hold; don't merge them into the target year or generate extra returns without direction.

Use the [retrieval workflow](references/retrieval.md) to look up sources and preserve citations in draft workpapers. For the target year, build the draft return and required schedules/forms only in approved tax software or approved local tooling with final year-matched forms. Provide the review copy plus reconciliation, missing-document list, and owner questions. If final forms, critical facts, or approved tooling are missing, deliver a clearly marked incomplete draft or workpaper instead; never call it complete.
