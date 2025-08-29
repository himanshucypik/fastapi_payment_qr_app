# app/routes/auth_routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import models, schemas
from app.databases import SessionLocal
from app.utils import auth_handler
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter()

def get_db():
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()

@router.post("/register", status_code=201)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
	db_user = db.query(models.User).filter(models.User.username == user.username).first()
	if db_user:
		raise HTTPException(status_code=400, detail="Username already exists")
	hashed_pw = auth_handler.hash_password(user.password)
	new_user = models.User(username=user.username, password=hashed_pw)
	db.add(new_user)
	db.commit()
	db.refresh(new_user)
	return {"message": "User created successfully"}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
	db_user = db.query(models.User).filter(models.User.username == form_data.username).first()
	if not db_user or not auth_handler.verify_password(form_data.password, db_user.password):
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
	token = auth_handler.create_access_token({"sub": db_user.username})
	return {"access_token": token, "token_type": "bearer"}
