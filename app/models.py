# app/models.py (excerpt)
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.databases import Base

class User(Base):
	__tablename__ = "users"
	id = Column(Integer, primary_key=True, index=True)
	username = Column(String, unique=True, index=True)
	password = Column(String)
	payments = relationship("Payment", back_populates="owner")

class Payment(Base):
	__tablename__ = "payments"
	id = Column(Integer, primary_key=True, index=True)
	upi_id = Column(String)
	name = Column(String)
	amount = Column(Float)
	created_at = Column(DateTime, default=datetime.utcnow)
	user_id = Column(Integer, ForeignKey("users.id"))
	owner = relationship("User", back_populates="payments")
