from decimal import Decimal, ROUND_HALF_UP

VAT_RATE = Decimal('0.05')
MAX_SUPPLY_DAYS = 30
BAISA = Decimal('0.001')


def money(value: Decimal) -> Decimal:
    return value.quantize(BAISA, rounding=ROUND_HALF_UP)


def calculate_dispensing(items: list[dict], stock: dict[str, int], plan: str) -> dict:
    subtotal = Decimal('0')
    vat_base = Decimal('0')

    for item in items:
        if item['qty'] > stock.get(item['code'], 0):
            return {
                'status': 'REJECTED',
                'reason': 'OUT_OF_STOCK'
            }

        if item['days'] > MAX_SUPPLY_DAYS:
            return {
                'status': 'REJECTED',
                'reason': 'LIMIT_EXCEEDED'
            }

        line = Decimal(str(item['price'])) * item['qty']
        subtotal += line
        vat_base += line * Decimal(str(item['taxable']))

    if subtotal == 0:
        return {
            'status': 'REJECTED',
            'reason': 'EMPTY_PRESCRIPTION'
        }

    if plan == 'GOLD':
        copay_rate = Decimal('0.20')
    elif plan == 'SILVER':
        copay_rate = Decimal('0.50')
    else:
        copay_rate = Decimal('1.00')

    patient_copay = money(subtotal * copay_rate)
    vat = money(vat_base * VAT_RATE)
    total = money(patient_copay + vat)

    return {
        'status': 'APPROVED',
        'subtotal': money(subtotal),
        'copay_rate': copay_rate,
        'patient_copay': patient_copay,
        'vat': vat,
        'total': total
    }
