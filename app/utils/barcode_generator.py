import barcode
from barcode.writer import ImageWriter
import os
import uuid

# output folder for generated barcodes
OUTPUT_DIR = "generated/barcodes"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_barcode(data: str) -> str:
	"""Generate a barcode image and return the file path"""
	# Use Code128 barcode format
	code128 = barcode.get("code128", data, writer=ImageWriter())

	# Unique filename
	filename = f"{uuid.uuid4().hex}.png"
	file_path = os.path.join(OUTPUT_DIR, filename)

	# Save barcode image
	code128.save(file_path.replace(".png", ""))  # library auto-adds .png

	return file_path
