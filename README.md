📌 FastAPI Payment & Barcode App

This is a FastAPI-based application that provides APIs for:

🔑 Authentication (login/signup)

💳 Payment Handling

🏷 Barcode Generation
🚀 Features

User authentication system

Payment APIs

Barcode generation API

Structured project layout with routers

Easy to run with Uvicorn

📂 Project Structure
fastapi_payment_qr_app/
│── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── utils/
│   │   ├── barcode_generator.py
│   │   ├── qr_generator.py
│   │   ├── auth_handler.py
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── barcode_routes.py
│   │   ├── qr_routes.py
│   │   ├── payment_routes.py
│── README.md
│── requirements.txt

🛠 Installation

1️⃣ Clone the repository

git clone https://github.com/your-username/fastapi-payment-barcode-app.git
cd fastapi-payment-barcode-app


2️⃣ Create a virtual environment

python3 -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows


3️⃣ Install dependencies

pip install -r requirements.txt

▶️ Run the App

Run the FastAPI app with Uvicorn:

uvicorn app.main:app --reload --port 8000

📖 API Endpoints
🔑 Authentication

POST /auth/signup → Register new user

POST /auth/login → Login user

💳 Payment

POST /payment/create → Create new payment

GET /payment/{id} → Get payment details

🏷 Barcode Generator

GET /barcode/generate?data=12345 → Generate a barcode image for given data

🧪 Testing

Open API Docs:

Swagger UI → http://127.0.0.1:8000/docs

ReDoc → http://127.0.0.1:8000/redoc

✅ Ready! अब यह README.md QR generator के बिना वाला clean version है।

क्या आप चाहोगे कि मैं example API requests (curl commands) भी डाल दूँ हर endpoint के लिए?

You said:
haa
ChatGPT said:

ठीक है 👍 अब मैं आपके लिए README.md को update करके उसमें हर endpoint के लिए example curl commands भी डाल रहा हूँ।
QR generator वाला हिस्सा पूरी तरह से हटा दिया गया है।

📌 FastAPI Payment & Barcode App

This is a FastAPI-based application that provides APIs for:

🔑 Authentication (login/signup)

💳 Payment Handling

🏷 Barcode Generation

⚠️ QR Code Generator endpoint has been removed from this version.

🚀 Features

User authentication system

Payment APIs

Barcode generation API

Structured project layout with routers

Easy to run with Uvicorn

📂 Project Structure
fastapi_payment_qr_app/
│── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── utils/
│   │   ├── barcode_generator.py
│   │   ├── qr_generator.py
│   │   ├── auth_handler.py
│   ├── routes/
│   │   ├── auth_routes.py
│   │   ├── barcode_routes.py
│   │   ├── qr_routes.py
│   │   ├── payment_routes.py
│── README.md
│── requirements.txt


🛠 Installation

1️⃣ Clone the repository

git clone https://github.com/your-username/fastapi-payment-barcode-app.git
cd fastapi-payment-barcode-app


2️⃣ Create a virtual environment

python3 -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows


3️⃣ Install dependencies

pip install -r requirements.txt

▶️ Run the App

Run the FastAPI app with Uvicorn:

uvicorn app.main:app --reload --port 8000

📖 API Endpoints
🔑 Authentication
➤ Signup
curl -X POST "http://127.0.0.1:8000/auth/signup" \
-H "Content-Type: application/json" \
-d '{"username": "john", "password": "secret"}'

➤ Login
curl -X POST "http://127.0.0.1:8000/auth/login" \
-H "Content-Type: application/json" \
-d '{"username": "john", "password": "secret"}'

💳 Payment
➤ Create Payment
curl -X POST "http://127.0.0.1:8000/payment/create" \
-H "Content-Type: application/json" \
-d '{"amount": 500, "currency": "INR", "description": "Test Payment"}'

➤ Get Payment Details
curl -X GET "http://127.0.0.1:8000/payment/1"

🏷 Barcode Generator
➤ Generate Barcode
curl -X GET "http://127.0.0.1:8000/barcode/generate?data=12345" \
--output barcode.png


👉 यह command barcode को generate करके barcode.png file में save कर देगा।

🧪 Testing

Open API Docs:

Swagger UI → http://127.0.0.1:8000/docs

ReDoc → http://127.0.0.1:8000/redoc