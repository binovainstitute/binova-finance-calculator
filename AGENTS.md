# AGENTS.md

Instructions for AI coding agents and autonomous assistants working with **Binova Finance Calculator**.

## Project Overview
- **Owner:** Binova Institute (PT Inovasi Berdampak Besar)
- **Web Page:** https://binovainstitute.com/finance-calculator/
- **Skill Entrypoint:** `SKILL.md`
- **Design Standard:** Zero external dependencies (Python 3 stdlib only), deterministic calculations, bilingual ID/EN support.

## Verification Rules
1. Never introduce third-party pip or npm dependencies into `scripts/`.
2. Run the automated test suite in `tests/` after any calculation change.
3. Preserve `LICENSE` (Apache-2.0), `LICENSE-DOCS` (CC BY-SA 4.0), and `NOTICE` attribution to Binova Institute.
4. Always spell out **Financial Decision Canvas** and **Financial Review Canvas** in full across documentation.
