from pydantic import BaseModel, Field
from datetime import date

class Invoice(BaseModel):

    invoice_number: str = Field(min_length=3)

    customer_name: str = Field(min_length=2)

    quantity: int = Field(ge=1)

    unit_price: float = Field(gt=0)

    total_amount: float = Field(gt=0)