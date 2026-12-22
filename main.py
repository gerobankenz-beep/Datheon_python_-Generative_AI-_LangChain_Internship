from models import Invoice
from pydantic import ValidationError
# practice import Student
from extractor import extract_invoice


# invoice_data = {
#     "invoice_number": "INV-001",
#     "customer_name": "Gerald",
#     "quantity": 1,
#     "unit_price": 800,
#     "total_amount": 1600
# }

# try:
#     invoice = Invoice.model_validate(invoice_data)
#     print(invoice)
# except ValidationError as error:
#     print("Invalid invoice information:")
#     print(error)

# std_data = {
#     "student_name": "Gerald",
#     "reg_number": "2025-08-41554",
#     "age": 27,
#     "course": "BCS",
#     "email": "gerobankenz@gmail.com"
# }

# try:
#     std = Student.model_validate(std_data)
#     print(std)
# except ValidationError as e:
#     print(e)    

print("---------------------------------------------")
print("     WELCOME TO MY INVOICE EXTRACTOR      ")
print("---------------------------------------------")
print("\n")
invoice_text = input("Enter invoice text: ")

invoice = extract_invoice(invoice_text)

print(f"Invoice No: {invoice.invoice_number}")
print(f"Customer Name: {invoice.customer_name}")

for item in invoice.items:
    print(f"Item Name: {item.item_name}\n Price: {item.unit_price}\n Qty: {item.quantity}\n")
print(f"Total Amount: {invoice.total_amount}")