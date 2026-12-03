# Nool shipping calculator specification

Calculate shipping in EGP using Python 3.11+ and only the standard library.
The function accepts a governorate, parcel weight in kg, and order total in EGP,
with numbers supplied as decimal strings or Decimal values. The CLI reads
orders.csv with columns order_id, customer, governorate, weight_kg, order_total
and prints CSV columns order_id, shipping_fee, error. Read UTF-8 including an
optional BOM. Keep processing bad rows, report an error per row, and exit 1 if
any row fails; otherwise exit 0. File/schema errors go to stderr and exit 1.

Zone 1 costs 50 EGP: Cairo, Giza. Zone 2 costs 65 EGP: Alexandria,
Qalyubia, Sharqia, Gharbia, Dakahlia, Beheira, Monufia. Zone 3 costs 85 EGP:
Aswan, Luxor, Qena, Sohag, Assiut, Minya, Red Sea, Matrouh.
Ignore surrounding whitespace and case. Other names give UNKNOWN_GOVERNORATE.
The base covers up to 2 kg; each extra kg or fraction costs 10 EGP.
Orders of at least 1500.00 EGP ship free. Validate inputs before free shipping:
weight must be finite and positive, total finite and nonnegative. Bad weight
gives INVALID_WEIGHT; bad total gives INVALID_ORDER_TOTAL. Validate governorate,
then weight, then total. Use Decimal for money and weight, never binary floats.
Empty files and missing required headers are errors. A header-only file is valid.

## Checks written before implementation

| Input (governorate, kg, EGP) | Expected |
| --- | --- |
| Cairo, 2.0, 300 | 50.00 |
| Giza, 2.01, 300 | 60.00 |
| Cairo, 3.01, 300 | 70.00 |
| Aswan, 2, 1500.00 | 0.00 |
| Cairo, 2, 1499.99 | 50.00 |
| `  gIzA  `, 1, 300 | 50.00 |
| Atlantis, 1, 300 | UNKNOWN_GOVERNORATE |
| Cairo, 0, 2000 | INVALID_WEIGHT |
| Cairo, NaN, 300 | INVALID_WEIGHT |
| Cairo, 1, -1 | INVALID_ORDER_TOTAL |

Additional policy choices above (negative totals, validation precedence, and CLI
errors) resolve cases the assignment leaves unspecified.
