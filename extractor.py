from models import Invoice
from prompts import create_invoice_prompt
from pydantic import ValidationError
import json
from gemini_client import generate_structured_response
from json import JSONDecodeError

def extract_invoice(invoice_text):
    
    prompt = create_invoice_prompt(invoice_text)

    response_schema = Invoice.model_json_schema()

    response = generate_structured_response(prompt, response_schema)

    try: 
        invoice_obj = json.loads(response.text)

        invoice = Invoice.model_validate(invoice_obj)

        return invoice
    except (JSONDecodeError, ValidationError) as e:
        raise e 