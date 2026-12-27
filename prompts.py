def create_invoice_prompt(invoice_text):

    prompt = f"""
    
    you are a professional invoice data extractor.
    Extract the following with their respective data types:
        . invoice number: String or null
        . invoice date: null
        . customer name: String or null
        . currency: string 
        . items: []
        . total amount: number
    Return strictly JSON format.
    Do not invent any missing information, mark any missing information as null.
    Return the items as JSON objects with these keys:
        . item name
        . unit price
        . quantity
    Return an array of empty objects if you can't find identifiable items.
    Follow these examples
        1. Invoice Number: INV-001
            Customer: Daniel
            Total: UGX 300,000

        Expected JSON format;
        {{
            "invoice_number": "INV-001",
            "customer_name": "Daniel",
            "currency": "UGX",
            "total_amount": 300000
        }}

        2. Invoice Number: INV-002
            Customer: Sandra
            Total: USD 150
        Expected JSON format;
        {{
            "invoice_number": "INV-002",
            "customer_name": "Sandra",
            "currency": "USD",
            "total_amount": 150
        }}

    Strictly follow the JSON format in the examples provided above.
    - Do not include Markdown code fences.
    - Do not include explanations outside the JSON object.
    - Do not calculate missing values.
    Invoice: {invoice_text}

    """

    return prompt

def create_resume_prompt(resume_text):

    prompt = f"""

    Your are a professional resume extractor, extract the following details
    . full name
    . email
    . skills
    . education
    . experince record

    resume: {resume_text}
    """

    return prompt