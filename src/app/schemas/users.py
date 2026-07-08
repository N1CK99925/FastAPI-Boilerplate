from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import ClassVar
class UserCreate(BaseModel):
    """Schema for creating a user."""
    email: EmailStr
    username: str = Field(min_length=3, max_length=50)

class UserUpdate(BaseModel):
    """Schema for updating a user (all fields optional)."""
    email: EmailStr | None = None
    username: str | None = Field(default=None, min_length=3, max_length=50)

class UserOut(BaseModel):
    """Schema for user responses."""
    id: int
    email: EmailStr
    username: str
    created_at: object
    is_active: bool
    
    model_config: ClassVar[ConfigDict] = ConfigDict(from_attributes=True)


