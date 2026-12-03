import contextlib
import csv
import io
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from shipping import shipping_fee, main


class ShippingTests(unittest.TestCase):
    def test_fees(self):
        for gov, weight, total, expected in [
            ('Cairo', '2.0', '300', '50.00'),
            ('Giza', '2.01', '300', '60.00'),
            ('Cairo', '3.01', '300', '70.00'),
            ('Aswan', '2', '1500.00', '0.00'),
            ('Cairo', '2', '1499.99', '50.00'),
            ('  gIzA  ', '1', '300', '50.00'),
            ('Alexandria', '1', '300', '65.00'),
            ('Red Sea', '4', '300', '105.00'),
            ('Cairo', '2.00000000000000000001', '1', '60.00'),
        ]:
            with self.subTest(gov=gov, weight=weight, total=total):
                self.assertEqual(shipping_fee(gov, weight, total), Decimal(expected))

    def test_errors_even_for_free_orders(self):
        for gov, weight, total, error in [
            ('Atlantis', '1', '300', 'UNKNOWN_GOVERNORATE'),
            ('Atlantis', '1', '2000', 'UNKNOWN_GOVERNORATE'),
            ('Cairo', '0', '2000', 'INVALID_WEIGHT'),
            ('Cairo', '-1', '1', 'INVALID_WEIGHT'),
            ('Cairo', 'NaN', '1', 'INVALID_WEIGHT'),
            ('Cairo', 'Infinity', '1', 'INVALID_WEIGHT'),
            ('Cairo', 'abc', '1', 'INVALID_WEIGHT'),
            ('Cairo', '1', '-1', 'INVALID_ORDER_TOTAL'),
            ('Cairo', '1', 'NaN', 'INVALID_ORDER_TOTAL'),
        ]:
            with self.subTest(error=error, weight=weight):
                with self.assertRaisesRegex(ValueError, '^' + error + '$'):
                    shipping_fee(gov, weight, total)

    def run_csv(self, content):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'orders.csv'
            path.write_text(content, encoding='utf-8')
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = main([str(path)])
            return code, out.getvalue(), err.getvalue()

    def test_bom_arabic_and_continue_after_error(self):
        code, out, err = self.run_csv(
            '\ufefforder_id,customer,governorate,weight_kg,order_total\n'
            '1,أمل,Cairo,0,300\n2,Ali,Giza,2.01,300\n')
        self.assertEqual(code, 1)
        rows = list(csv.DictReader(io.StringIO(out)))
        self.assertEqual(rows[0]['error'], 'INVALID_WEIGHT')
        self.assertEqual(rows[1]['shipping_fee'], '60.00')
        self.assertEqual(err, '')

    def test_empty_missing_header_and_header_only(self):
        for content, expected in [('', 1), ('wrong\n', 1),
                ('order_id,customer,governorate,weight_kg,order_total\n', 0)]:
            with self.subTest(content=content):
                self.assertEqual(self.run_csv(content)[0], expected)

    def test_short_row(self):
        code, out, _ = self.run_csv(
            'order_id,customer,governorate,weight_kg,order_total\n1,Ali,Cairo\n')
        self.assertEqual(code, 1)
        self.assertIn('INVALID_WEIGHT', out)


if __name__ == '__main__':
    unittest.main()
