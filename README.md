# Tax Prep 2026: a complex-workflow skill demo

**Connection requirements:** [Connected components, setup and verification](docs/CONNECTIONS.md).

## 85-second demo

[Watch or download the captioned demo (MP4)](https://raw.githubusercontent.com/jonathon2333/tax-prep-2026/main/demo/tax-prep-2026.mp4) · [Caption file (SRT)](demo/tax-prep-2026.srt)

See one synthetic case proceed to review, another stop because a W-2 is missing, and the scorecard from a 100-case synthetic test. The demo uses structured 2025 federal inputs and AI narration. It does not demonstrate PDF intake or filing.

**2026 filing season · 2025 tax year.** The [standalone skill](skill-only/README.md) uses final 2025 IRS rules and Form 1040. The repository was renamed from `tax-prep-2027` to `tax-prep-2026` to match the filing season. Historical version tags and pinned evidence are unchanged.

A portfolio example: mixed-year intake, source-grounded reconciliation, IRS form routing, and a human filing gate. **Synthetic demonstration only; not commercial tax software, tax advice, or proof of filing accuracy.**

- [Skill](SKILL.md) and [IRS filing map](references/federal-filing.md)
- [Local retrieval](references/retrieval.md), [50-case matrix](evals/matrix.md), and [evaluation protocol](evals/README.md)
- Run local tests: `python -m unittest discover -s tests -v`.
- Quality loop: reproduce each failure with synthetic evidence, log its owner and acceptance test (Linear optional), make one scoped improvement, rerun all 50 cases, and bump the semantic version when verified. Record the model version and run method, separate fixes from measured gains, and never replace an earlier scorecard. Review diffs for private information before publication.
