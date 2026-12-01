# exercises/validated-contacts/app/routers/contacts.py
# L3 — Contact book endpoints

from fastapi import APIRouter, HTTPException, Query, status
from app.schemas.contact import ContactCreate, ContactUpdate, ContactResponse, ContactCategory

from typing import Optional
from datetime import datetime

router = APIRouter()

# In-memory storage
contacts: list[dict] = []
_next_id = 1


@router.post("/", response_model=ContactResponse, status_code=status.HTTP_201_CREATED)
def create_contact(contact: ContactCreate):
    """Creates a new contact."""

    global _next_id
    new_contact = {
        "id": _next_id,
        **contact.model_dump(),
        "created_at": datetime.now().isoformat()
    }
    contacts.append(new_contact)
    _next_id +=1
    return new_contact

@router.get("/", response_model=list[ContactResponse])
def list_contacts(category: Optional[ContactCategory] = Query(None)):
    """
    Returns all contacts.
    Optionally filter by category using ?category=work

    TODO: Return contacts filtered by category if provided, otherwise all.
    """
    if category:
        return [c for c in contacts if c["category"]== category]
    return contacts


# TODO: GET /{contact_id} — get a single contact by id
@router.get("/{contact_id}", response_model=ContactResponse)
def get_contact(contact_id: int):
    """
    Returns a single contact by ID.

    TODO: Search contacts, raise 404 if not found.
    """
    for contact in contacts:
        if contact["id"] == contact_id:
            return contact
    raise HTTPException(status_code=404, detail="Contact not found")


# TODO: PATCH /{contact_id} — partially update a contact
# Use contact_data.model_dump(exclude_unset=True) to only update provided fields
@router.patch("/{contact_id}", response_model=ContactResponse)
def update_contact(contact_id: int, contact_data: ContactUpdate):
    """
    Partially updates a contact.

    Key concept: model_dump(exclude_unset=True) returns only the fields the
    client actually sent, so fields they didn't include are left unchanged.

    TODO:
    1. Find the contact (raise 404 if missing)
    2. Get the update dict with exclude_unset=True
    3. Update only those keys on the stored contact
    4. Return the updated contact
    """
    for contact in contacts:
        if contact["id"] == contact_id:
            update_data = contact_data.model_dump(exclude_unset=True)
            contact.update(update_data)
            return contact
    raise HTTPException(status_code=404, detail="Contact not found")