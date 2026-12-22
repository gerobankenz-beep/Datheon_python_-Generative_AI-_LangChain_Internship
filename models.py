from pydantic import BaseModel, Field, field_validator
from datetime import date
from decimal import Decimal

class InvoiceItem(BaseModel):

    item_name: str = Field(min_length=1)

    unit_price: Decimal = Field(ge=0)

    quantity: Decimal = Field(gt=0)


class Invoice(BaseModel):
    invoice_number: str | None = None

    invoice_date: date | None = None

    customer_name: str | None = None

    currency: str | None = None

    @field_validator("currency")
    @classmethod
    def validate_currency(cls, value):
        if value is not None:
            value = value.upper()
        return value

    items: list[InvoiceItem] = Field(default_factory = list)

    total_amount: Decimal | None = None
