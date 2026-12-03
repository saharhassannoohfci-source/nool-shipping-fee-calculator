# Shipping calculator code review

## Scope and evidence

This review covers the implementation, verified test results, and remaining CSV-validation issues. Tool attribution is recorded in README.md and PROMPTS.md.

Implementation reviewed: commit `a9405f0`. On December 3, 2026, all five tests passed on Python 3.15.2:

```powershell
python -m unittest discover -s tests -v
```

The additional probes below were actually executed using `ShippingTests().run_csv()` from [tests/test_shipping.py](tests/test_shipping.py). They are not yet regression tests. The original spec does not explicitly reject duplicate headers, blank order identifiers, or missing customer values. The proposed rejection behavior clarifies those unspecified cases; these are robustness findings rather than failures of the stated fee rules.

## 1. What worked well

- **Weight boundaries and free shipping:** `test_fees` passed. Cairo at 2.0 kg returns 50.00 EGP; Giza at 2.01 kg returns 60.00 EGP; Cairo at 3.01 kg returns 70.00 EGP; Aswan at exactly 1500.00 EGP returns 0.00 EGP. The test also checks 1499.99 EGP and a tiny fraction above 2 kg. Exact integer ceiling arithmetic preserves that fraction.
- **Validation before free shipping:** `test_errors_even_for_free_orders` passed. Zero weight on a 2000 EGP order still raises INVALID_WEIGHT; an unknown governorate still raises UNKNOWN_GOVERNORATE on a free order.
- **UTF-8 BOM and continuing after errors:** `test_bom_arabic_and_continue_after_error` passed with an Arabic customer name. An invalid first row reports INVALID_WEIGHT, the next valid row returns 60.00 EGP, and the final exit code is 1.

## 2. Problems found

### Problem 1: duplicate headers silently change the fee

Code in `a9405f0`:

```python
reader = csv.DictReader(source, strict=True)
if not required.issubset(reader.fieldnames or []):
    raise ValueError('MISSING_REQUIRED_HEADERS')
```

Reproducing input:

```csv
order_id,customer,governorate,weight_kg,order_total,weight_kg
D1,Ali,Cairo,2.01,300,2
```

Expected behavior: reject the ambiguous schema before calculating. Actual: `D1,50.00,`, exit 0, no diagnostic. The first weight would produce 60.00 EGP, but DictReader silently uses the second. The intended weight cannot be determined reliably from this malformed file.

How found: executed the CSV through the test helper and inspected status, stdout and stderr. `strict=True` looks reassuring but does not reject duplicate headers. Why it matters: a duplicated spreadsheet column can cause a plausible lower shipping charge without alerting Nool.

### Problem 2: a calculated charge can have no order identifier

Code in `a9405f0`:

```python
writer.writerow([row['order_id'], format(fee, '.2f'), ''])
```

Reproducing input:

```csv
order_id,customer,governorate,weight_kg,order_total
,Ali,Cairo,1,300
```

Expected proposed behavior: report a row error with its line number and exit 1 after processing. Actual: `,50.00,`, exit 0.

How found: ran the input through the same helper. Header presence is validated, but the order_id value is never checked. Why it matters: Nool cannot reliably reconcile this charge with an order.

### Problem 3: a missing CSV field can go unnoticed

Code in `a9405f0`:

```python
if None in row:
    raise ValueError('INVALID_ROW')
```

Reproducing input:

```csv
order_id,governorate,weight_kg,order_total,customer
M1,Cairo,1,300
```

Expected proposed behavior: INVALID_ROW and final exit 1 because a declared required field is absent. Actual: `M1,50.00,`, exit 0.

How found: ran a short row with customer last. `None in row` checks dictionary keys, catching extra CSV fields. Missing fields instead produce None values. Missing numeric fields fail later validation; a missing customer is unused and escapes detection. Why it matters: accepting a truncated export hides missing customer data needed in later fulfilment steps, even though this field does not affect the fee.

## 3. Changes made and changes still needed

No shipping.py corrections were made during this review. All three findings remain reproducible; no original/fix commit pair is claimed. The five existing tests do not cover these probes.

Actual earlier preparation changes:

| Change | Reason | Verification | Commit |
| --- | --- | --- | --- |
| Replaced the manual sample CSV with generator output | Deliver reproducible seeded data | Ran make_data.py and inspected the seven explicit edge rows | `a9405f0` |
| Updated README verification status | Remove the obsolete statement that tests had never run | Five tests passed on Python 3.15.2 | `817e094` |

Recommended corrections, not completed fixes:

| Proposed change | Problem | Verification to add |
| --- | --- | --- |
| Reject duplicate field names | 1 | Duplicate weight headers produce a schema error and no fee |
| Require a nonempty order ID and identify its row when absent | 2 | Blank ID reports an error; later valid rows still run |
| Check required field values for None and define blank-value policy | 3 | A missing final customer field produces INVALID_ROW |

SPEC.md and the existing tests were not changed after implementation began. Agree the additional schema rules before extending either file; then add regression tests, fix the code separately, and record actual results and commit IDs here.

## 4. Reflection

The implementation handled the tested fee boundaries and exact arithmetic well.
CSV validation needs manual review because malformed inputs can still produce plausible fees.
Passing the current tests establishes the covered behavior, not complete input robustness.
A useful extra rule is: "Reject duplicate CSV headers and missing required field values before calculating shipping."


