from pydantic import BaseModel, Field
from typing import List

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class MatrixRequest(BaseModel):
    matriz_a: List[List[float]] = Field(..., description="Primera matriz")
    matriz_b: List[List[float]] = Field(..., description="Segunda matriz")

class UserInfo(BaseModel):
    id: int
    username: str
