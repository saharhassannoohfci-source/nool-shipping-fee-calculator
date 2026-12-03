# Nool shipping calculator

Option A of the Week 4 assignment. Python 3.11+, standard library only.
Calculates EGP shipping fees and reports invalid orders without stopping later rows.

## Run

```powershell
python make_data.py
python shipping.py orders.csv
python -m unittest discover -s tests -v
```

The sample intentionally contains two errors: EDGE-05 is an unknown governorate
and EDGE-06 has zero weight. The CLI should therefore exit 1; other rows still
produce fees. Free shipping does not bypass validation.

The committed CSV contains 30 synthetic rows produced by the seeded generator.
The first seven rows deliberately cover all six required tricky cases and the
additional 3.01 kg boundary. No real personal data is used.

## Status and provenance

Prepared by OpenAI Codex, not GitHub Copilot. The spec and tests were saved
before the implementation. All five unittest tests passed on Python 3.15.2 on December 3, 2026. The dataset generator was run and its seven explicit edge rows inspected. Python 3.11 compatibility has not been tested on a 3.11 interpreter.
This is a reference implementation and a starting point, not a completed record
of the required Copilot exercise. See [PROMPTS.md](PROMPTS.md) and
[CRITIQUE.md](CRITIQUE.md).

## Finish the assignment honestly

1. Read the spec, inspect the CSV, and review the tests yourself. The assignment
   asks for your own checks and critique; adapt these aids and disclose assistance.
2. Preserve this reference separately. Start your Copilot exercise from the spec,
   rules and your reviewed tests. Commit that baseline before implementing.
3. Use Copilot Ask or Plan to discuss implementation, inline suggestions for one
   step, and Agent for another. Record actual prompts, model and outcomes.
4. Build in two or three small steps. Run tests, inspect the entire diff, and
   commit each step. Commit generated code before fixing any observed defects.
5. Investigate real problems; do not insert bugs to manufacture critique evidence.
   Record the original and fix commit IDs and verify each fix.
6. Write your own critique using the worksheet. If checks or spec changed after
   implementation began, explain exactly what changed and why.
7. Push to a GitHub repository and send its link to your mentor. This session
   has not contacted anyone.

Suggested baseline commands, after terminal access works:

```powershell
git add SPEC.md .github/copilot-instructions.md tests .gitignore
git commit -m "Define shipping rules and acceptance checks"
```

Use your configured Git identity. If Git reports dubious ownership, verify that
this is your folder before adding the exact folder to Git's safe.directory list.
Do not disable ownership checks globally.

