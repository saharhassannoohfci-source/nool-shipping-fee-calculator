# Nool shipping calculator

Python 3.11+, standard library only. Calculates shipping fees in EGP and reports invalid orders while continuing with valid rows.

## Run

```powershell
python make_data.py
python shipping.py orders.csv
python -m unittest discover -s tests -v
```

The generator uses seed 42 and produces 30 synthetic UTF-8 rows with Arabic and English names. The first seven rows explicitly cover the required edge cases, including 2.0 kg, 2.01 kg, exactly 1500.00 EGP, mixed-case Giza with surrounding spaces, an unknown governorate, zero weight, and 3.01 kg.

EDGE-05 and EDGE-06 intentionally contain invalid inputs. Running the sample returns exit code 1 and still prints fees for valid rows. Free shipping does not bypass input validation.

## Verification

All five tests passed on Python 3.15.2 on December 3, 2026. Python 3.11 has not been tested directly. The spec and tests were saved before implementation.

[CRITIQUE.md](CRITIQUE.md) records verified strengths, three outstanding CSV-validation issues, and recommended changes. [PROMPTS.md](PROMPTS.md) records the prompts and outcomes.

## Attribution

Code and review were prepared with OpenAI Codex. GitHub Copilot modes were not used; confirm with the mentor whether this meets the exercise requirements.
