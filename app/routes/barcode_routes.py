from fastapi import APIRouter, Query
from app.utils.barcode_generator import create_barcode
from fastapi.responses import FileResponse
import os

router = APIRouter()

@router.get("/generate")
def generate_barcode(data: str = Query(..., description="Data for barcode")):
	file_path = create_barcode(data)
	return FileResponse(file_path, media_type="image/png", filename=os.path.basename(file_path))
