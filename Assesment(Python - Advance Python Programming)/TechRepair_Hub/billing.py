import os

TAX_RATE = 0.18

def generate_invoice(service_cost, parts_cost, customer_name):
    try:
        if service_cost < 0 or parts_cost < 0:
            raise ValueError("Cost cannot be negative")

        subtotal = service_cost + parts_cost
        tax = subtotal * TAX_RATE
        total = subtotal + tax

        invoice_text = f"""
Customer: {customer_name}
Service Cost: {service_cost}
Parts Cost: {parts_cost}
Tax: {tax}
Total Amount: {total}
"""

        os.makedirs("invoices", exist_ok=True)
        filename = f"invoices/{customer_name}_invoice.txt"

        with open(filename, "w") as f:
            f.write(invoice_text)

        return total

    except Exception as e:
        return f"Billing Error: {e}"
