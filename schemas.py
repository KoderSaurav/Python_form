
import re
from pydantic import BaseModel, Field, field_validator


class ContactCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=5, max_length=150)
    message: str = Field(min_length=5)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            raise ValueError("Invalid email address")
        return value


class ContactResponse(BaseModel):
    id: int
    name: str
    email: str
    message: str

    class Config:
        from_attributes = True
