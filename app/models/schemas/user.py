from pydantic import BaseModel, EmailStr,validator
from typing import Optional


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: Optional[str] = "user"
    
    
    @validator("password")
    def password_length(cls, v):
        if len(v) < 6:
            raise ValueError("Password too short (min 6 chars)")
        if len(v) > 72:
            raise ValueError("Password too long (max 72 chars)")
        return v


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True



from pydantic import BaseModel, EmailStr

class LoginSchema(BaseModel):
    email: EmailStr
    password: str

class TokenSchema(BaseModel):
    access_token: str
    token_type: str

