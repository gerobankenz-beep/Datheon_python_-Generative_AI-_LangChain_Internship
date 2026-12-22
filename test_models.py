from models import Invoice
from models import InvoiceItem
from pydantic import ValidationError

invoice_data = {
    "invoice_number": "INV-001",
    "invoice_date": "2026-12-17",
    "customer_name": "Gerald",
    "currency": "UGX",
    "items": [
        {"item_name": "Smart phone",
        "unit_price": 600000,
        "quantity": 4 },
        {"item_name": "Burger",
        "unit_price": 45000,
        "quantity": 12}
    ],
    "total_amount": 2940000
}


invoice_data2 = {
    "invoice_number": "INV-001",
    "customer_name": "Gerald",
    "currency": "UGX",
    "items": [
       {
        "item_name": "Laptop",
        "unit_price": -500000,
        "quantity": 2
        }

    ],
    "total_amount": 2940000
}

try: 
    invoice = Invoice.model_validate(invoice_data2)
    
    print("Invoice Number:", invoice.invoice_number)
    print("Customer:", invoice.customer_name)
    print("Date:", invoice.invoice_date)
    #print("Items:", invoice.items)

    for item in invoice.items:
        print(
            item.item_name,
            item.unit_price,
            item.quantity
        )
except ValidationError as e: 
    print(e)