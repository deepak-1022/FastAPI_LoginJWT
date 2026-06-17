from pydantic import BaseModel, Field

class SignupRequest(BaseModel):
    name: str
    mobile: str = Field(min_length=10, max_length=10)
    address: str
    password: str = Field(min_length=8)
    email: str = Field(pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",example="user@example.com")

class Data(BaseModel):
    name:str
    email:str
    mobile:str


class SignupResponse(BaseModel):
    message:str
    data:Data

class LoginRequest(BaseModel):
    email: str = Field(example ="user@example.com")
    password: str = Field(min_length=8)

class LoginResponse(BaseModel):
    message: str
    access_token: str
