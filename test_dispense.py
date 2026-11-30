import unittest
from decimal import Decimal
from dispense import calculate_dispensing


class TestCalculateDispensing(unittest.TestCase):
    def test_p1_empty_prescription(self):
        result = calculate_dispensing([], {}, 'GOLD')
        self.assertEqual(result['status'], 'REJECTED')
        self.assertEqual(result['reason'], 'EMPTY_PRESCRIPTION')

    def test_p2_out_of_stock(self):
        items = [{
            'code': 'INSULIN-PEN',
            'price': '4.500',
            'qty': 20,
            'days': 14,
            'taxable': 0
        }]
        result = calculate_dispensing(
            items,
            {'INSULIN-PEN': 15},
            'GOLD'
        )
        self.assertEqual(result['status'], 'REJECTED')
        self.assertEqual(result['reason'], 'OUT_OF_STOCK')

    def test_p3_supply_limit_exceeded(self):
        items = [{
            'code': 'AMOX-500',
            'price': '2.500',
            'qty': 2,
            'days': 45,
            'taxable': 0
        }]
        result = calculate_dispensing(
            items,
            {'AMOX-500': 40},
            'GOLD'
        )
        self.assertEqual(result['status'], 'REJECTED')
        self.assertEqual(result['reason'], 'LIMIT_EXCEEDED')

    def test_p4_gold_rx(self):
        items = [{
            'code': 'AMOX-500',
            'price': '2.500',
            'qty': 2,
            'days': 14,
            'taxable': 0
        }]
        result = calculate_dispensing(
            items,
            {'AMOX-500': 40},
            'GOLD'
        )
        self.assertEqual(result['status'], 'APPROVED')
        self.assertEqual(result['subtotal'], Decimal('5.000'))
        self.assertEqual(result['copay_rate'], Decimal('0.20'))
        self.assertEqual(result['patient_copay'], Decimal('1.000'))
        self.assertEqual(result['vat'], Decimal('0.000'))
        self.assertEqual(result['total'], Decimal('1.000'))

    def test_p5_silver_taxable_otc(self):
        items = [{
            'code': 'VITC-1000',
            'price': '3.000',
            'qty': 2,
            'days': 30,
            'taxable': 1
        }]
        result = calculate_dispensing(
            items,
            {'VITC-1000': 25},
            'SILVER'
        )
        self.assertEqual(result['status'], 'APPROVED')
        self.assertEqual(result['subtotal'], Decimal('6.000'))
        self.assertEqual(result['copay_rate'], Decimal('0.50'))
        self.assertEqual(result['patient_copay'], Decimal('3.000'))
        self.assertEqual(result['vat'], Decimal('0.300'))
        self.assertEqual(result['total'], Decimal('3.300'))

    def test_p6_self_pay_prescription(self):
        items = [{
            'code': 'PARA-500',
            'price': '1.250',
            'qty': 4,
            'days': 10,
            'taxable': 0
        }]
        result = calculate_dispensing(
            items,
            {'PARA-500': 50},
            'SELF_PAY'
        )
        self.assertEqual(result['status'], 'APPROVED')
        self.assertEqual(result['subtotal'], Decimal('5.000'))
        self.assertEqual(result['copay_rate'], Decimal('1.00'))
        self.assertEqual(result['patient_copay'], Decimal('5.000'))
        self.assertEqual(result['vat'], Decimal('0.000'))
        self.assertEqual(result['total'], Decimal('5.000'))

    def test_p7_gold_mixed_rx_and_otc(self):
        items = [
            {
                'code': 'AMOX-500',
                'price': '2.500',
                'qty': 2,
                'days': 14,
                'taxable': 0
            },
            {
                'code': 'VITC-1000',
                'price': '3.000',
                'qty': 1,
                'days': 30,
                'taxable': 1
            }
        ]
        result = calculate_dispensing(
            items,
            {'AMOX-500': 40, 'VITC-1000': 25},
            'GOLD'
        )
        self.assertEqual(result['status'], 'APPROVED')
        self.assertEqual(result['subtotal'], Decimal('8.000'))
        self.assertEqual(result['copay_rate'], Decimal('0.20'))
        self.assertEqual(result['patient_copay'], Decimal('1.600'))
        self.assertEqual(result['vat'], Decimal('0.150'))
        self.assertEqual(result['total'], Decimal('1.750'))


if __name__ == '__main__':
    unittest.main()
