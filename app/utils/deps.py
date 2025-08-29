# app/utils/deps.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.databases import SessionLocal
from app import models
from app.utils import auth_handler

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_db():
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> models.User:
	payload = auth_handler.decode_access_token(token)
	username: str | None = payload.get("sub")
	if username is None:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
	user = db.query(models.User).filter(models.User.username == username).first()
	if user is None:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
	return user
