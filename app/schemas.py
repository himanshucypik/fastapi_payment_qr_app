from pydantic import BaseModel
from typing import List
from datetime import datetime

class UserCreate(BaseModel):
	username: str
	password: str

class UserLogin(BaseModel):
	username: str
	password: str

class PaymentCreate(BaseModel):
	upi_id: str
	name: str
	amount: float

class PaymentOut(BaseModel):
	id: int
	upi_id: str
	name: str
	amount: float
	created_at: datetime

	class Config:
		orm_mode = True
