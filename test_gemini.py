from models import Invoice
from gemini_client import generate_structured_response
from pydantic import ValidationError
import json

prompt = """
   Extract the invoice details from the text below:
   Invoice Number: INV-001
   Date: 2026-12-17
   Customer: Gerald Rubangakene
   Currency: UGX
   Items:
    -Smart phone: 4 units at 600000 each
    -Burger: 12 units at 24000 each
    Total: 2688000
"""

response_schema = Invoice.model_json_schema()
response = generate_structured_response(prompt, response_schema)
invoice_object = json.loads(response.text)
try: 
    invoice = Invoice.model_validate(invoice_object)
    print(invoice)
except ValidationError as e:
    print(e)