import qrcode
import io
from fastapi.responses import StreamingResponse

def create_qr(data: str):
	qr = qrcode.make(data)
	img_io = io.BytesIO()
	qr.save(img_io, format="PNG")
	img_io.seek(0)
	return StreamingResponse(img_io, media_type="image/png")

def create_payment_qr(upi_id: str, name: str, amount: float):
	data = f"upi://pay?pa={upi_id}&pn={name}&am={amount}&cu=INR"
	return create_qr(data)
