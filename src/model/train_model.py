# 1. Import các thư viện cần thiết
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
import os
from pathlib import Path

# 2. Load lại dữ liệu (giả sử đã clean cơ bản như bước trước)
# Dùng đường dẫn tuyệt đối tính từ vị trí file này
script_dir = Path(__file__).parent
data_path = script_dir / '../../data/raw/telco-customer-churn/versions/1/WA_Fn-UseC_-Telco-Customer-Churn.csv'
df = pd.read_csv(data_path)

# --- Tái hiện lại bước clean nhanh (cho chắc chắn) ---
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df.dropna(inplace=True)
df.drop(columns=['customerID'], inplace=True)
df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})

# 3. Tách Feature (X) và Target (y)
X = df.drop('Churn', axis=1)
y = df['Churn']

# 4. Chia tập Train (80%) và Test (20%)
# Stratify=y để đảm bảo tỉ lệ Churn ở 2 tập là như nhau (quan trọng!)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"Số lượng tập Train: {X_train.shape}")
print(f"Số lượng tập Test: {X_test.shape}")

# 5. ĐỊNH NGHĨA PIPELINE XỬ LÝ (QUAN TRỌNG)
# Phân loại các cột
numeric_features = ['tenure', 'MonthlyCharges', 'TotalCharges']
categorical_features = ['gender', 'SeniorCitizen', 'Partner', 'Dependents', 
                        'PhoneService', 'MultipleLines', 'InternetService', 
                        'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 
                        'TechSupport', 'StreamingTV', 'StreamingMovies', 
                        'Contract', 'PaperlessBilling', 'PaymentMethod']

# Pipeline cho dữ liệu số: Điền số 0 vào ô trống -> Chuẩn hóa (Scale) về khoảng nhỏ
numeric_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

# Pipeline cho dữ liệu chữ: Điền 'missing' vào ô trống -> Mã hóa thành số (OneHot)
categorical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='constant', fill_value='missing')),
    ('onehot', OneHotEncoder(handle_unknown='ignore'))
])

# Gom 2 pipeline lại thành bộ xử lý tổng (Preprocessor)
preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numeric_features),
        ('cat', categorical_transformer, categorical_features)
    ])

# 6. Chạy thử Preprocessor xem nó biến đổi dữ liệu thế nào
X_train_processed = preprocessor.fit_transform(X_train)

print("\nĐã xử lý xong dữ liệu!")
print(f"Kích thước dữ liệu sau khi One-hot Encoding: {X_train_processed.shape}")
# Bạn sẽ thấy số cột tăng lên từ ~20 lên ~46 cột do OneHotEncoder tách các chữ thành cột số

# 7. Train Model
from sklearn.ensemble import RandomForestClassifier
import joblib

# Tạo model
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)

# Train model
print("\n🚀 Bắt đầu train model...")
model.fit(X_train_processed, y_train)
print("✅ Train model xong!")

# 8. Lưu model và preprocessor
# Tính đường dẫn tới thư mục saved_models
model_dir = script_dir / '../../saved_models'
model_dir.mkdir(parents=True, exist_ok=True)

# Lưu cả preprocessor và model
model_path = model_dir / 'churn_model.pkl'
preprocessor_path = model_dir / 'preprocessor.pkl'

joblib.dump(model, model_path)
joblib.dump(preprocessor, preprocessor_path)

print(f"\n💾 Đã lưu model tại: {model_path}")
print(f"💾 Đã lưu preprocessor tại: {preprocessor_path}")

# 9. Test thử trên test set
X_test_processed = preprocessor.transform(X_test)
accuracy = model.score(X_test_processed, y_test)
print(f"\n📊 Accuracy trên tập test: {accuracy:.4f} ({accuracy*100:.2f}%)")