# app/routes/payment_routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.databases import SessionLocal
from app import models, schemas
from app.utils.qr_generator import create_payment_qr
from app.utils.deps import get_db, get_current_user

router = APIRouter()

@router.post("/generate", response_model=schemas.PaymentOut)
def generate_payment(payment: schemas.PaymentCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
	db_payment = models.Payment(
		upi_id=payment.upi_id,
		name=payment.name,
		amount=payment.amount,
		user_id=current_user.id
	)
	db.add(db_payment)
	db.commit()
	db.refresh(db_payment)
	return db_payment

@router.get("/qr")
def payment_qr(upi_id: str, name: str, amount: float, current_user: models.User = Depends(get_current_user)):
	# return image streaming response
	return create_payment_qr(upi_id, name, amount)

@router.get("/history", response_model=list[schemas.PaymentOut])
def my_payments(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
	payments = db.query(models.Payment).filter(models.Payment.user_id == current_user.id).order_by(models.Payment.created_at.desc()).all()
	return payments
