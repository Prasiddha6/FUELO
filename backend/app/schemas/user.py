from pydantic import BaseModel


class UserLogin(BaseModel):
    phone: str
    password: str


class UserRegister(BaseModel):
    full_name: str
    phone: str
    password: str
    role: str