# exercises/validated-contacts/app/schemas/contact.py
# L3 — Pydantic schemas for Contact
#
# Your task: Define three Pydantic v2 schemas for the contact book API.
# Use Field() for constraints, a custom validator for email, and an Enum
# for the category field.


from pydantic import BaseModel, Field, field_validator, ConfigDict
from typing import Optional
from enum import Enum

class ContactCategory(str, Enum):
    personal = "personal"
    work = "work"
    family = 'family'


class ContactCreate(BaseModel):
    """Schema for creating a new contact."""
    first_name: str = Field(min_length=1, max_length=50)
    last_name: str = Field(min_length=1, max_length=50)
    email: str = Field(min_length=5, max_length=50)
    phone: Optional[str] = Field(default=None, min_length=10, max_length=15)
    category:  ContactCategory

    @field_validator("email")
    @classmethod
    def email_must_contain_at(cls, v: str):
        if "@" not in v:
            raise ValueError("email must contain @")
        return v.lower()
        
class ContactUpdate(BaseModel):
    """Schema for partially updating a contact (all fields optional)."""
    first_name: Optional[str] = Field(default=None, min_length=1, max_length=50)
    last_name: Optional[str] = Field(default=None, min_length=1, max_length=50)
    email: Optional[str] = Field(default=None, min_length=5, max_length=50)
    phone: Optional[str] = Field(default=None, min_length=10, max_length=15)
    category:  Optional[ContactCategory] = None

    @field_validator("email")
    @classmethod
    def email_must_contain_at(cls, v: Optional[str]):
        if v is not None and "@" not in v:
            raise ValueError("email must contain @")
        return v.lower() if v else v

class ContactResponse(ContactCreate):
    """Schema for returning contact data in API responses."""
    id: int
    created_at: str

    model_config = ConfigDict(from_attributes=True)
