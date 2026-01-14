import sys
import os
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pathlib import Path

# 1. Định nghĩa Input Schema (Pydantic)
# Đây là lớp "Bảo vệ" - kiểm tra dữ liệu đầu vào có đúng định dạng không
class CustomerData(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float

# 2. Khởi tạo App FastAPI
app = FastAPI(
    title="Customer Churn Prediction API",
    description="API dự đoán khả năng rời bỏ của khách hàng viễn thông",
    version="1.0.0"
)

# 3. Load Model và Preprocessor (Chỉ load 1 lần khi app khởi động)
# Sử dụng đường dẫn tương đối thông minh để tìm file model
BASE_DIR = Path(__file__).resolve().parent.parent.parent  # Trỏ về thư mục gốc dự án
MODEL_PATH = BASE_DIR / "saved_models" / "churn_model.pkl"
PREPROCESSOR_PATH = BASE_DIR / "saved_models" / "preprocessor.pkl"

try:
    model = joblib.load(MODEL_PATH)
    preprocessor = joblib.load(PREPROCESSOR_PATH)
    print(f"Đã load model thành công từ: {MODEL_PATH}")
    print(f"Đã load preprocessor thành công từ: {PREPROCESSOR_PATH}")
except FileNotFoundError as e:
    print(f"LỖI: Không tìm thấy file: {e}")
    print("Vui lòng chạy file train_model.py trước để tạo model và preprocessor.")
    model = None
    preprocessor = None

# 4. Định nghĩa Endpoint (Cửa giao dịch)
@app.get("/")
def home():
    return {"message": "Welcome to Churn Prediction API. Go to /docs to try it out!"}

@app.post("/predict")
def predict_churn(data: CustomerData):
    if not model or not preprocessor:
        raise HTTPException(status_code=500, detail="Model hoặc Preprocessor chưa được load.")

    try:
        # Bước 1: Chuyển dữ liệu từ JSON (Pydantic) sang DataFrame
        input_data = data.dict()
        df = pd.DataFrame([input_data])

        # Bước 2: Xử lý dữ liệu bằng preprocessor (quan trọng!)
        df_processed = preprocessor.transform(df)

        # Bước 3: Dự đoán
        prediction = model.predict(df_processed)[0]                 # 0 hoặc 1
        probability = model.predict_proba(df_processed)[0][1]       # Xác suất lớp 1 (Rời bỏ)

        # Bước 4: Trả về kết quả
        result = {
            "prediction": "Churn (Rời bỏ)" if prediction == 1 else "No Churn (Ở lại)",
            "churn_probability": round(float(probability), 4),
            "risk_level": "High" if probability > 0.7 else ("Medium" if probability > 0.4 else "Low")
        }
        return result

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))