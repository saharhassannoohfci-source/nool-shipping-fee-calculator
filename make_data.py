"""Generate 30 synthetic UTF-8 orders using seed 42."""
import csv
import random
from pathlib import Path


def generate(path='orders.csv'):
    rng = random.Random(42)
    rows = [
        ['EDGE-01', 'أمل', 'Cairo', '2.0', '300.00'],
        ['EDGE-02', 'Omar', 'Giza', '2.01', '300.00'],
        ['EDGE-03', 'مريم', 'Aswan', '1.5', '1500.00'],
        ['EDGE-04', 'Nour', '  gIzA  ', '1', '400.00'],
        ['EDGE-05', 'علي', 'Atlantis', '1', '300.00'],
        ['EDGE-06', 'Sara', 'Cairo', '0', '2000.00'],
        ['EDGE-07', 'سلمى', 'Cairo', '3.01', '1499.99'],
    ]
    for index in range(8, 31):
        rows.append([f'ORD-{index:02}', rng.choice(['أحمد', 'Layla', 'يوسف', 'Mona']),
                     rng.choice(['Cairo', 'Giza', 'Alexandria', 'Qena']),
                     rng.choice(['0.5', '1', '2', '2.01', '3.01', '5']),
                     f'{rng.randrange(100, 2001)}.00'])
    with Path(path).open('w', encoding='utf-8', newline='') as target:
        writer = csv.writer(target)
        writer.writerow(['order_id', 'customer', 'governorate', 'weight_kg', 'order_total'])
        writer.writerows(rows)


if __name__ == '__main__':
    generate()
