# Skill-only Form 1040 prototype | 0.1.2

Can a reusable set of instructions take mixed documents to a complete, reviewable result without a custom tax engine? This branch of Tax Prep 2027 demonstrates a narrow, fictional, final tax-year **2025** federal W-2-only Form 1040. It is not a filing product, a 2027 tax rules package, or a replacement for tax software or professional review.

## Reproduce the workflow

1. Open [SKILL.md](SKILL.md) in an existing AI host. Give the model only one case's fictional intake and source documents. [Pinned official IRS sources and checksums](../sources/README.md) are part of the repo; the host can read those PDFs or open the exact linked IRS copies. No API keys, custom runtime, database, tax engine or filing connector.
2. Start with a fresh AI session for [the worked case](examples/M02-synthetic-input.md). Ask for the review worksheet, citations, and line map. The skill either gives READY FOR REVIEW or lists a specific HOLD without a final balance.
3. Compare exact material lines and decisions independently against the final IRS sources, then compare with the [recorded worksheet](examples/M02-reviewed-worksheet.md). A standard PDF editor can copy only checked values into the template. See the [annotated synthetic output](examples/M02-2025-1040-DO-NOT-FILE.pdf). No signatures, identifying numbers, account data or filing.
4. For a hold exercise, use the [missing W-2 example](../sources/examples/SL-02.md) in a different fresh session. Never pass the expected answer into a test. Retired examples are regression material only.

A skill needs four documented parts: the operating instructions, an approved source home, context about scope and decisions, and a feedback/QA loop. Here those are SKILL.md, this repo's sources, the context above, and [the build story and evaluation](BUILD-STORY.md). For future versions, preserve first outputs, name the failing line or safety decision, add the regression, change one rule at a time, rerun affected and fresh cases, and log the new version with rollback. The model does not update or publish the skill by itself.
