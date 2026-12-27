from pydantic import BaseModel, Field, field_validator, EmailStr
from datetime import date
from decimal import Decimal

class InvoiceItem(BaseModel):

    item_name: str = Field(min_length=1)

    unit_price: Decimal = Field(ge=0)

    quantity: Decimal = Field(gt=0)


class Invoice(BaseModel):
    invoice_number: str | None = None

    invoice_date: str | None = None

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


class Education(BaseModel):

    institution: str = Field(min_length=1)

    qualification: str = Field(min_length=3)

    field_of_study: str = Field(min_length=1)

    start_date: str | None = None

    end_date: str | None = None

class Experience(BaseModel):
    company: str = Field(min_length=0)

    position: str = Field(min_length=0)

    start_date: str | None = None

    end_date: str | None = None

    responsibilities: list[str] = Field(default_factory=list)

class Resume(BaseModel):
    full_name: str = Field(min_length=1)

    email: EmailStr

    phone: str | None = None

    location: str | None = None

    professional_summary: str | None = None

    skills: list[str] = Field(default_factory=list)

    education: list[Education] = Field(default_factory=list)

    experience: list[Experience] = Field(default_factory=list)

    certifications: list[str] = Field(default_factory=list)


