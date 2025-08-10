from pydantic import BaseModel, Field
from typing import List, Optional


class LoginRequest(BaseModel):
    website: str = Field(..., description="Website key, e.g., 'fo1' or 'fo2'")
    username: str
    password: str


class Deal(BaseModel):
    id: str
    name: str
    has_file: bool = False


class LoginResponse(BaseModel):
    token: str
    deals: List[Deal]


class ErrorResponse(BaseModel):
    detail: str
    code: Optional[str] = None