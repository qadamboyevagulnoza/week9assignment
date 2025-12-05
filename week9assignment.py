def calculate_total(invoice_text):
    lines = invoice_text.split("\n")
    subtotal = 0
    discount = 0
    tax_rate = 0

    for line in lines:
        clean_line = line.strip()
        if "TAX:" in clean_line:
            parts = clean_line.split(':')
            rate_string = parts[1].strip()
            percentage = rate_string.replace('%', '')
            tax_rate = float(percentage) / 100.0

        elif "DISCOUNT:" in clean_line:
            parts = clean_line.split(':')
            amount_string = parts[1].strip()
            discount = float(amount_string.replace('$', ''))

        elif "@" in clean_line and "x $" in clean_line:
            at_parts = clean_line.split('@')
            x_parts = at_parts[1].split('x $')
            quantity = float(x_parts[0].strip())
            price = float(x_parts[1].strip())
            subtotal += quantity * price

    cost_after_discount = subtotal - discount
    grand_total = cost_after_discount * (1.0 + tax_rate)
    return (f"${grand_total:.2f}")


invoice1 = """Laptop @ 1 x $1250.00
Mouse @ 2 x $25.50
TAX: 8%
DISCOUNT: $50.00"""
print(calculate_total(invoice1))

invoice2 = """Book @ 3 x $15.00
Pen @ 10 x $1.50
TAX: 5%"""
print(calculate_total(invoice2))

invoice3 = """Monitor @ 1 x $300.00
Keyboard @ 1 x $75.00
DISCOUNT: $25.00
TAX: 0%"""
print(calculate_total(invoice3))