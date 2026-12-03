"""Nool shipping calculator: python shipping.py orders.csv."""
import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation

ZONES = {
    **dict.fromkeys(('cairo', 'giza'), 50),
    **dict.fromkeys(('alexandria', 'qalyubia', 'sharqia', 'gharbia',
                     'dakahlia', 'beheira', 'monufia'), 65),
    **dict.fromkeys(('aswan', 'luxor', 'qena', 'sohag', 'assiut', 'minya',
                     'red sea', 'matrouh'), 85),
}


def number(value, error, positive=False):
    try:
        if not isinstance(value, (str, Decimal)):
            raise ValueError(error)
        result = Decimal(value)
        if not result.is_finite() or result < 0 or (positive and result == 0):
            raise ValueError(error)
        return result
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError(error) from None


def shipping_fee(governorate, weight_kg, order_total):
    """Return Decimal EGP; invalid inputs raise a stable ValueError code."""
    key = governorate.strip().casefold() if isinstance(governorate, str) else ''
    if key not in ZONES:
        raise ValueError('UNKNOWN_GOVERNORATE')
    weight = number(weight_kg, 'INVALID_WEIGHT', positive=True)
    total = number(order_total, 'INVALID_ORDER_TOTAL')
    if total >= Decimal('1500.00'):
        return Decimal('0.00')
    # Exact ceiling prevents Decimal context rounding at tiny weight boundaries.
    numerator, denominator = weight.as_integer_ratio()
    extra = max(0, (numerator - 2 * denominator + denominator - 1) // denominator)
    return Decimal(f'{ZONES[key] + extra * 10}.00')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', nargs='?', default='orders.csv')
    args = parser.parse_args(argv)
    failed = False
    try:
        with open(args.path, encoding='utf-8-sig', newline='') as source:
            reader = csv.DictReader(source, strict=True)
            required = {'order_id', 'customer', 'governorate', 'weight_kg', 'order_total'}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError('MISSING_REQUIRED_HEADERS')
            writer = csv.writer(sys.stdout, lineterminator='\n')
            writer.writerow(['order_id', 'shipping_fee', 'error'])
            for row in reader:
                try:
                    if None in row:
                        raise ValueError('INVALID_ROW')
                    fee = shipping_fee(row['governorate'], row['weight_kg'], row['order_total'])
                    writer.writerow([row['order_id'], format(fee, '.2f'), ''])
                except ValueError as error:
                    failed = True
                    writer.writerow([row.get('order_id') or '', '', str(error)])
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
